# Pac-Bird LAN & Análise de Firmware (Lab)

Experimento prático feito no Linux com apoio de IA (Codex e assistente de chat) durante meus estudos de ADS e Cibersegurança. A ideia inicial era tentar modificar um repetidor Wi-Fi genérico (**Ayision AYS-WR01**, referência `WR01M_upgrade.img`) para hospedar um jogo offline na rede local; na prática, o projeto virou uma auditoria de risco de firmware e um pivot para servidor HTTP local em Python.

## O que foi feito

1. **Inspeção do firmware (decisão de não arriscar):**
   - Análise da imagem extraída (`2480`, ~2,43 MB, sistema **eCos** para arquitetura **MIPS little-endian** com blocos HTML e referências a **CRC**).
   - Sem shell de recuperação confiável e sem forma garantida de recalcular todos os CRCs, reempacotar e fazer flash teria alto risco de *brick* (inutilizar o aparelho).
2. **Pivot para hospedagem local:**
   - Criação do jogo **Pac-Bird** em arquivo único (`Pac-Bird/index.html`) usando HTML5 Canvas, CSS e JavaScript (com pontuação e recorde em `localStorage`).
   - Servidor local em Python (`serve_pac_bird.py`) configurado para fazer *bind* em `0.0.0.0:8000` e exibir o IPv4 local ao iniciar.
3. **Rede, firewall e testes de acesso:**
   - Liberação da porta `8000/tcp` no **UFW** (`sudo ufw allow 8000/tcp`).
   - Testes de conectividade na rede `192.168.15.x` (PC em `192.168.15.7` via `enp2s0`), incluindo diagnóstico de visibilidade entre PC e celular na rede local/repetidor.

## Estrutura do repositório

```text
├── README.md
├── serve_pac_bird.py
└── Pac-Bird/
    └── index.html
    
<img width="628" height="772" alt="image" src="https://github.com/user-attachments/assets/7e94c864-a895-4185-b07d-a331129666cc" />
<img width="458" height="689" alt="image" src="https://github.com/user-attachments/assets/2b34f298-ef42-4a89-8a6a-ad7135c84ed6" />
<img width="499" height="701" alt="image" src="https://github.com/user-attachments/assets/37717843-7bba-4ac1-932d-35e77668e4ec" />
