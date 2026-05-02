# AsisttoScout

AsisttoScout es un agente de prospección comercial que detecta en Internet personas o negocios con intención de comprar servicios (por ejemplo, chatbots de WhatsApp), prioriza leads y sugiere outreach personalizado.

## Objetivo

Encontrar oportunidades reales de venta usando señales de intención de compra en fuentes públicas, clasificarlas con IA y exportarlas a un CRM para seguimiento.

## Capacidades clave

- **Discovery multifuente**: monitorea fuentes configurables (RSS, páginas públicas, APIs y exportaciones manuales).
- **Detección de intención**: clasifica textos en niveles de intención (`high`, `medium`, `low`, `none`).
- **Extracción de datos**: identifica empresa, contacto, canal, problema y urgencia.
- **Scoring de lead**: puntúa automáticamente para priorizar ventas.
- **Generación de outreach**: crea primer mensaje personalizado y propuesta de valor.
- **Compliance**: agrega banderas de riesgo para evitar spam y respetar términos de uso.

## Estructura

- `asisttoscout/config.py`: configuración del agente.
- `asisttoscout/models.py`: modelos de datos de lead, señales y puntuación.
- `asisttoscout/scoring.py`: motor de scoring configurable.
- `asisttoscout/intelligence.py`: lógica de clasificación de intención.
- `asisttoscout/outreach.py`: plantillas de primer contacto.
- `asisttoscout/connectors.py`: parsing de señales desde RSS.
- `asisttoscout/dedup.py`: deduplicación por huella de señal.
- `asisttoscout/reporting.py`: resumen agregado de resultados.
- `asisttoscout/pipeline.py`: flujo completo de procesamiento.
- `asisttoscout/cli.py`: CLI para correr el agente en modo lote.

## Uso rápido

```bash
python -m asisttoscout.cli run --input data/sample_signals.jsonl --output out/leads.jsonl --summary out/summary.json
python -m asisttoscout.cli prospect --leads out/leads.jsonl --vertical clínica --limit 10 --output out/prospects.jsonl
```

## Desarrollo

```bash
python -m pytest
```

## Roadmap recomendado

1. Conectar fuentes reales (APIs permitidas por plataforma).
2. Añadir embeddings + deduplicación semántica.
3. Integrar CRM (HubSpot/Pipedrive) y notificaciones (Slack/Telegram).
4. Añadir evaluación continua de precisión del scoring.

