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
    
<table>
  <tr>
    <td width="33%" align="center" valign="top"><img src="images/pac-bird1.png" width="300" alt="Tela inicial do Pac-Bird"></td>
    <td width="33%" align="center" valign="top"><img src="images/pac-bird2.png" width="300" alt="Gameplay com pontuação no Pac-Bird"></td>
    <td width="33%" align="center" valign="top"><img src="images/pac-bird3.png" width="300" alt="Tela de Game Over do Pac-Bird"></td>
  </tr>
</table>

https://github.com/user-attachments/assets/76934573-fe7f-4731-bb8c-7ed5c5407121

