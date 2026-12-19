# ara1966 · Italian Regional Pasta Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Formas regionales, sus salsas clásicas y cantidades exactas.**

## Qué hace

Un atlas de ocho formas regionales italianas — del orecchiette de Apulia al malloreddus de Cerdeña — cada una con su salsa clásica, tiempo de cocción y cantidades exactas para tus porciones y apetito: pasta seca, salsa, agua de la pasta y sal.

## Demo (determinista, sin conexión)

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

![Captura de pantalla](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1966 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1966 serve        # http://127.0.0.1:19660
./bin/ara1966 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1966","porta":19660}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/atlas` | cálculo principal, cuerpo JSON como `exemplo/atlas.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos centrales, validación, determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Los tiempos son puntos de partida para pasta seca; las formas frescas o enrolladas a mano cuecen más rápido: prueba un minuto antes. Los volúmenes de salsa suponen consistencia de cobertura, no sopa. Los maridajes regionales son los clásicos, no reglas: cocina lo que amas.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
