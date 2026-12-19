# ara1966 · Italian Regional Pasta Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Formatos regionais, seus molhos clássicos e quantidades exatas.**

## O que faz

Um atlas de oito formatos regionais italianos — do orecchiette da Puglia ao malloreddus da Sardenha — cada um com seu molho clássico, tempo de cozimento e quantidades exatas para suas porções e apetite: massa seca, molho, água da massa e sal.

## Demo (determinística, offline)

```bash
./bin/ara1966 demo
./bin/ara1966 atlas exemplo/atlas.json
```

```json
{
  "shape": "tagliatelle",
  "region": "emilia_romagna",
  "classic_sauce": "bolognese",
  "servings": 4,
  "dry_pasta_g": 400,
  "sauce_ml": 480,
  "pasta_water_ml": 4000,
  "salt_g": 40.0,
  "cook_min": 7,
  "warnings": [
    "reserve_water"
  ]
}
```

![Captura de tela](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1966 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1966 serve        # http://127.0.0.1:19660
./bin/ara1966 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês por padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1966","porta":19660}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/atlas` | cálculo principal, corpo JSON como `exemplo/atlas.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos centrais, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Os tempos são pontos de partida para massa seca; formatos frescos ou enrolados à mão cozinham mais rápido — prove um minuto antes. Os volumes de molho supõem consistência de revestimento, não sopa. Os pares regionais são os clássicos, não regras: cozinhe o que você ama.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
