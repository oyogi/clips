<div align="center">

# YouTube Clips

**Transforme vídeos legendados do YouTube em cortes verticais com enquadramento automático e destaque por palavra.**

![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776ab?logo=python&logoColor=white)
[![CI](https://github.com/oyogi/clips/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/oyogi/clips/actions/workflows/ci.yml)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-1a5fb4)](LICENSE)

[Instalação](#instalação) · [Primeiro corte](#primeiro-corte) · [GPU](docs/gpu.md) · [Publicação](docs/publishing.md) · [English](README.md)

</div>

Cole o link no terminal, use o ChatGPT no navegador para selecionar trechos das legendas e traga a seleção de volta em JSON. O FFmpeg gera cada corte localmente em **MP4 de 1080 × 1920**. Você pode salvar os arquivos sem chave de API e sem conectar um canal do YouTube.

| Enquadramento | Quando usar | Resultado |
| --- | --- | --- |
| **Faces** | Entrevistas e conversas | Acompanha um rosto ou empilha duas imagens com a legenda no meio. Mantém o quadro inteiro quando há um grupo ou nenhum rosto. |
| **Black** | Slides, demonstrações e gravações de tela | Mantém a imagem inteira sobre fundo preto durante todo o corte. |

O modo Faces acompanha as pessoas visíveis sem distinguir quem está falando. Mantém o enquadramento por pelo menos quatro segundos para evitar trocas por falhas breves de detecção. O destaque dourado de cada palavra usa tempos estimados a partir das legendas originais.

## Instalação

Use Linux com **Python 3.12 ou posterior**. Instale as ferramentas abaixo pelo gerenciador de pacotes da sua distribuição.

- `ffmpeg` e `ffprobe` com libass, AAC e suporte a H.264 via VA-API, libx264 ou libopenh264.
- Node.js ou Deno para baixar o vídeo do YouTube.
- `wl-copy`, `xclip`, `xsel` ou Python do sistema com GTK 3 para a área de transferência. Se a cópia falhar, o programa mostra o texto no terminal.

```bash
git clone https://github.com/oyogi/clips.git
cd clips
```

Com o [uv](https://docs.astral.sh/uv/), verifique o hardware e inicie a sessão interativa.

```bash
uv run --locked clips.py doctor
uv run --locked clips.py
```

<details>
<summary>Instalar com pip</summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
youtube-clips doctor
youtube-clips
```

Com as dependências instaladas, `python clips.py` e `python -m clipper` também funcionam.

</details>

O comando `doctor` testa separadamente a codificação e a detecção de rostos. A VA-API pode codificar o vídeo mesmo quando o detector usa a CPU. Consulte o [guia de GPU](docs/gpu.md) para configurar os drivers.

## Primeiro corte

1. Cole o link de um vídeo do YouTube que você tenha permissão para reutilizar. O programa pula vídeos sem legendas com marcações de tempo válidas.
2. Pressione Enter para gerar um corte ou peça até 100. Escolha **Faces** ou **Black**.
3. Revise o texto antes de colar no ChatGPT. Ele inclui o título, as legendas e os tempos de cada trecho. O vídeo é baixado enquanto você faz a seleção.
4. Cole a resposta JSON no terminal. Pressione **Ctrl+D** ou digite `END` em uma linha separada e tecle Enter. Se a validação falhar, cole a resposta corrigida.
5. Para salvar apenas no computador, recuse a oferta de envio. Abra a pasta com data e hora criada em `output/`.

```text
output/
└── 20261201-143000-123456/
    ├── clip-01.mp4
    └── clip-01.txt
```

O TXT contém título, descrição, hashtags e o título completo do vídeo original. Quando só um corte é concluído, o programa também tenta copiar esse texto para a área de transferência. O vídeo de origem e os arquivos intermediários são temporários.

## Publicação opcional

> [!WARNING]
> O envio solicita visibilidade **pública** e marca o vídeo como **conteúdo não destinado a crianças**. O modo automático pula a revisão e a confirmação final. Abrir a fila pode retomar envios pendentes.

Siga o [guia de conexão e agendamento](docs/publishing.md) para configurar um cliente OAuth do Google para computador. Mantenha as credenciais fora do repositório. No modo interativo, revise os cortes e os horários antes de confirmar.

Todos os envios começam imediatamente. Os vídeos agendados ficam privados até o horário de publicação. Mantenha o computador conectado e os MP4s no lugar até o YouTube aceitar cada envio e agendamento. Horários futuros exigem pelo menos dez minutos de antecedência. Se o prazo passar, o agendamento falha.

| Comando | Função |
| --- | --- |
| `youtube-clips` | Criar cortes e decidir se deseja publicar |
| `youtube-clips doctor` | Testar o codificador e o detector de rostos |
| `youtube-clips accounts` | Conectar, trocar ou desconectar um canal |
| `youtube-clips queue` | Ver envios, cancelar pendências ou tentar novamente |
| `youtube-clips auto-setup` | Definir a espera inicial e o intervalo entre publicações |
| `youtube-clips auto` | Usar Faces e enviar os cortes concluídos sem revisão |

Com uv, use `uv run --locked clips.py` seguido pelo mesmo subcomando. O modo automático também exige que você cole a resposta JSON no terminal.

## Desenvolvimento

```bash
uv sync --locked
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy
uv run --locked python -m unittest discover -s tests
uv build
```

Os testes de agendamento rodam offline. A distribuição wheel e o arquivo de código-fonte em `dist/` incluem o modelo e as licenças. Sem uv, instale `build` no ambiente virtual e rode `python -m build`. A [configuração do projeto](pyproject.toml) define as regras do Ruff e do mypy.

O modelo [OpenCV YuNet](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) mantém a [licença MIT e os créditos originais](clipper/assets/LICENSE-YuNet).

[Como contribuir](CONTRIBUTING.md) · [Relatar um problema](https://github.com/oyogi/clips/issues/new?template=bug.yml) · [Segurança](SECURITY.md)
