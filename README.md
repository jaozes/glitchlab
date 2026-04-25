<div align="center">
<img width="1200" height="475" alt="GHBanner" src="https://github.com/user-attachments/assets/0aa67016-6eaf-458a-adb2-6e31a0763ed6" />
</div>

# GlitchLab — Python / Streamlit Edition

Aplicação desktop/web para aplicar efeitos de glitch em imagens, agora 100% em **Python + Streamlit + NumPy**.

## Requisitos

- Python 3.9+
- pip

## Instalação

1. Clone o repositório e entre na pasta:
   ```bash
   cd glitchlab
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Executar Localmente

```bash
streamlit run app.py
```

O app será iniciado em `http://localhost:8501`.

## Funcionalidades

- **Upload de imagens** (PNG, JPG, WEBP, BMP)
- **Filtros de glitch** via NumPy:
  - RGB Split
  - Displacement
  - Noise Floor
  - Scanlines
- **Seed aleatória** para variação de resultados
- **Preview em tempo real**
- **Comparar original** (toggle)
- **Exportação PNG**
- **Console de logs** estilizado

## Estrutura

```
glitchlab/
├── app.py              # App principal Streamlit
├── glitch_engine.py    # Motor de efeitos NumPy
├── requirements.txt    # Dependências Python
└── README.md           # Este arquivo
```

## Tecnologias

- **Streamlit** — UI interativa
- **NumPy** — Processamento de imagem de alta performance
- **Pillow** — Manipulação de imagens

---

> ⚡ GlitchLab PY_CORE — Native Python Acceleration Enabled

