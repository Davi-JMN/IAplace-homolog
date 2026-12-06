import os
import sys
from unittest.mock import MagicMock, patch
import pytest

raiz_projeto = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if raiz_projeto not in sys.path:
    sys.path.insert(0, raiz_projeto)

from src.bot.engine import MotorDialogo
from src.prompts.system_prompt_base import SYSTEM_INSTRUCTION


def _criar_resposta_mock(texto: str, total_tokens: int = 120):
    resposta = MagicMock()
    resposta.text = texto
    resposta.usage_metadata = MagicMock()
    resposta.usage_metadata.total_token_count = total_tokens
    return resposta


@pytest.fixture
def ambiente_mockado(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "chave-teste-mock-ci")
    with patch("src.bot.engine.genai.Client") as mock_client_cls:
        mock_client = MagicMock()
        mock_chat = MagicMock()
        mock_client.chats.create.return_value = mock_chat
        mock_client_cls.return_value = mock_client
        yield mock_client, mock_chat


def test_erro_sem_api_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with patch("src.bot.engine.load_dotenv"):
        with pytest.raises(ValueError, match="GEMINI_API_KEY"):
            MotorDialogo()


def test_regressao_prompt_e_temperatura(ambiente_mockado):
    mock_client, _ = ambiente_mockado
    MotorDialogo()

    assert isinstance(SYSTEM_INSTRUCTION, str)
    assert len(SYSTEM_INSTRUCTION.strip()) > 50

    _, kwargs = mock_client.chats.create.call_args
    config = kwargs["config"]
    assert config.system_instruction == SYSTEM_INSTRUCTION
    assert config.temperature == pytest.approx(0.2)


def test_envio_mensagem_e_contagem_tokens(ambiente_mockado):
    _, mock_chat = ambiente_mockado
    mock_chat.send_message.return_value = _criar_resposta_mock(
        "Qual condição você usaria para encerrar esse laço?",
        total_tokens=185,
    )

    motor = MotorDialogo()
    resultado = motor.enviar_mensagem("Como faço um loop while?")

    assert resultado["texto"] == "Qual condição você usaria para encerrar esse laço?"
    assert resultado["tokens"] == 185
    assert motor.total_tokens_sessao == 185


def test_mensagem_vazia_nao_consome_api(ambiente_mockado):
    _, mock_chat = ambiente_mockado
    motor = MotorDialogo()

    resultado = motor.enviar_mensagem("   ")

    assert resultado["tokens"] == 0
    assert "digite uma dúvida" in resultado["texto"].lower()
    mock_chat.send_message.assert_not_called()


def test_deteccao_looping_reinicia_contexto(ambiente_mockado):
    mock_client, mock_chat = ambiente_mockado
    resposta_repetitiva = "\n".join(["Linha repetida em loop"] * 8)
    mock_chat.send_message.return_value = _criar_resposta_mock(
        resposta_repetitiva,
        total_tokens=300,
    )

    motor = MotorDialogo()
    resultado = motor.enviar_mensagem("Explique recursão")

    assert "reiniciei o contexto" in resultado["texto"].lower()
    assert motor.total_tokens_sessao == 0
    assert mock_client.chats.create.call_count == 2


def test_resiliencia_rate_limit_429_apos_retries(ambiente_mockado):
    _, mock_chat = ambiente_mockado
    erro_429 = Exception("429 RESOURCE_EXHAUSTED: Quota exceeded")
    mock_chat.send_message.side_effect = erro_429

    motor = MotorDialogo(max_retries=2, backoff_base=0.01)
    resultado = motor.enviar_mensagem("O que é ponteiro em C?")

    assert resultado["tokens"] == 0
    assert "tente mais tarde" in resultado["texto"].lower()
    assert mock_chat.send_message.call_count == 3


def test_resiliencia_recupera_falha_transitoria_503(ambiente_mockado):
    _, mock_chat = ambiente_mockado
    erro_503 = Exception("503 UNAVAILABLE: Service temporarily overloaded")
    resposta_ok = _criar_resposta_mock("Vamos analisar por partes.", total_tokens=95)
    mock_chat.send_message.side_effect = [erro_503, resposta_ok]

    motor = MotorDialogo(max_retries=2, backoff_base=0.01)
    resultado = motor.enviar_mensagem("Como funciona pilha?")

    assert resultado["texto"] == "Vamos analisar por partes."
    assert resultado["tokens"] == 95
    assert mock_chat.send_message.call_count == 2


@patch("src.bot.engine.time.sleep")
@patch("src.bot.engine.genai.Client")
def test_resiliencia_erro_500_e_timeout(mock_client_cls, mock_sleep, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "chave-teste-mock")
    mock_chat = MagicMock()
    mock_client_cls.return_value.chats.create.return_value = mock_chat

    mock_chat.send_message.side_effect = RuntimeError("500 INTERNAL server error")
    motor = MotorDialogo(max_retries=1, backoff_base=0.1)
    resultado_500 = motor.enviar_mensagem("Explique ponteiros")
    assert "falha interna" in resultado_500["texto"].lower()
    assert resultado_500["tokens"] == 0

    mock_chat.send_message.side_effect = TimeoutError("Connection timeout")
    resultado_timeout = motor.enviar_mensagem("Explique recursão")
    assert "tempo limite" in resultado_timeout["texto"].lower()
    assert resultado_timeout["tokens"] == 0


@patch("src.bot.engine.genai.Client")
def test_parser_markdown_e_latex_fecha_blocos_abertos(mock_client_cls, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "chave-teste-mock")
    motor = MotorDialogo()

    codigo_quebrado = "Veja o código:\n```python\nx = 10"
    assert motor.formatar_resposta_markdown(codigo_quebrado).count("```") == 2

    formula_quebrada = "E a fórmula:\n$$x^2 + y^2"
    assert motor.formatar_resposta_markdown(formula_quebrada).count("$$") == 2


@patch("src.bot.engine.genai.Client")
def test_streaming_envia_trechos_e_contabiliza_tokens(mock_client_cls, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "chave-teste-mock")
    mock_chat = MagicMock()
    mock_client_cls.return_value.chats.create.return_value = mock_chat

    chunk1 = MagicMock(text="Olá, ", usage_metadata=None)
    chunk2 = MagicMock(text="vamos estudar!", usage_metadata=MagicMock(total_token_count=42))
    mock_chat.send_message_stream.return_value = iter([chunk1, chunk2])

    motor = MotorDialogo()
    meta = {}
    trechos = list(motor.enviar_mensagem_stream("Oi", resultado_meta=meta))

    assert trechos == ["Olá, ", "vamos estudar!"]
    assert meta["tokens"] == 42
    assert motor.ultimos_tokens_turno == 42
    assert motor.total_tokens_sessao == 42
