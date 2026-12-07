# desafio-brute-force-medusa keylogger e ransoware
# Simulando um Ataque de Brute Force com Medusa e Kali Linux

Projeto prático desenvolvido para demonstrar a execução controlada de um ataque de força bruta contra um serviço SSH vulnerável em ambiente de laboratório isolado, seguido de medidas de mitigação.

## Ambiente Utilizado
- **Máquina Atacante:** Kali Linux (VirtualBox - Rede Host-Only)
- **Máquina Alvo:** Metasploitable 2 (`10.223.42.77`)
- **Ferramentas:** Nmap, Medusa e OpenSSH

## Etapas Executadas
1. **Reconhecimento:** Identificação da porta `22/tcp` (SSH) aberta no alvo `10.223.42.77` utilizando o `nmap`.
2. **Ataque de Força Bruta:** Execução do `medusa` com listas de utilizadores e senhas (`-M ssh`), descobrindo a credencial válida `msfadmin:msfadmin`.
3. **Validação de Acesso:** Ligação SSH autenticada no Metasploitable 2 (`ssh -o HostKeyAlgorithms=+ssh-rsa -o PubkeyAcceptedKeyTypes=+ssh-rsa msfadmin@10.223.42.77`).

## Evidências
As capturas de tela da varredura, da execução do Medusa e do acesso SSH validado encontram-se anexadas neste repositório:
- `1796042950844.jpg`
- `1796042950877.jpg`
- `1796042950905.jpg`
- `1796042950962.jpg`

## Medidas de Prevenção
- Desativar a autenticação por palavra-passe no SSH (`PasswordAuthentication no`) e utilizar chaves criptográficas fortes.
- Utilizar mecanismos de bloqueio automático após tentativas falhadas (como **Fail2Ban**).
- Substituir credenciais padrão e aplicar políticas de complexidade de senhas.
- Desativar algoritmos legados inseguros (como `ssh-rsa` e `ssh-dss`).
