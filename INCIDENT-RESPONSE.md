# Resposta a incidentes: rodovida-dados

1. **Detectar**: CI/ZAP/uptime falhando, alerta de secret scanning ou
   canário A49 disparado.
2. **Conter**: revogar o segredo exposto na origem (nunca só apagar o
   commit), pausar deploy do Pages se a página estiver adulterada.
3. **Corrigir**: commit corretivo via API, CI verde no novo HEAD,
   Pages reverificado (200 + CSP + console silencioso).
4. **Registrar**: causa, impacto e trava de regressão no
   THREAT-MODEL e no CHANGELOG; achado vira teste/trava na mesma
   passada.
5. **Comunicar**: canal privado de vulnerabilidades do GitHub
   (Private Vulnerability Reporting) para relatos externos.
