# Prowler em português, para AWS e Azure

**Um guia de consulta em português para entender e usar o Prowler.** O [Prowler](https://github.com/prowler-cloud/prowler) é uma ferramenta gratuita e de código aberto que procura falhas de segurança em nuvens. A documentação e os resultados dele são em inglês. Este projeto explica tudo em linguagem simples, para AWS e Azure.

### 👉 [Abrir o dashboard](https://powercybersec.github.io/dashboard-prowler/)

Não precisa instalar nada: basta abrir o link.

![Tela inicial do dashboard](imagens/inicio.png)

## Para quem é

Estudantes, analistas e equipes que querem avaliar a segurança de uma nuvem com o Prowler e preferem ler em português.

## Como usar

1. **Prepare e execute.** Siga o guia do dashboard para instalar e executar o Prowler, em laboratório ou na empresa.
2. **Veja o resultado.** O Prowler gera, no seu computador, um relatório com `PASS` (aprovado) e `FAIL` (reprovado).
3. **Entenda e corrija.** Procure no dashboard o código da verificação que falhou, por exemplo `s3_bucket_public_access`, e leia o risco e o que fazer.

## O que ele não faz

- Não analisa a sua nuvem. Quem faz isso é o Prowler, executado por você.
- Não pede senha nem credencial, e não lê relatórios.
- Não é um produto oficial do Prowler, da AWS ou da Microsoft.

## O que você encontra

- **Guia de execução**, do acesso à limpeza, com caminhos separados para laboratório e empresa.
- **897 verificações** (687 de AWS e 210 de Azure), cada uma com o que é conferido, o risco e o que fazer.
- **76 padrões mapeados**, como CIS, ISO 27001, NIST e PCI DSS, com a parcela que o Prowler verifica sozinho.
- **Filtros** por nuvem, severidade, serviço, categoria e padrão, com o comando do Prowler pronto para copiar.
- **Explicação do ThreatScore**, a pontuação do próprio Prowler.

![Lista de verificações](imagens/verificacoes.png)

Para usar sem internet, baixe o arquivo [`index.html`](index.html) e abra no navegador. Os filtros e o progresso do guia ficam só no seu navegador.

## Limites

- As traduções são próprias, resumidas e não oficiais. O texto original em inglês está em cada ficha.
- Os comandos do Prowler foram conferidos na CLI 5.55.0. Os que dependem de uma conta AWS ou Azure não foram executados em uma nuvem real. Teste primeiro em laboratório.
- Os textos de padrões com direitos autorais não são reproduzidos. Veja [AVISOS.md](AVISOS.md).
- Ter um requisito coberto por uma verificação não significa estar em conformidade com o padrão.

## Como atualizar o dashboard (para desenvolvedores)

> **Você não precisa desta parte para usar o dashboard.** Ela serve para quem quer alterar o projeto ou gerar a página de novo. Estes comandos não executam o Prowler e não analisam nenhuma nuvem.

A página `index.html` é montada a partir dos arquivos públicos do Prowler e das traduções deste repositório. Para gerá-la, instale Git, Python 3.10 ou superior e Node.js 18 ou superior. Depois, dentro da pasta deste projeto, execute:

```bash
git clone -c core.longpaths=true --depth 1 --branch 5.55.0 https://github.com/prowler-cloud/prowler ../prowler
npm install
npm run dados
npm run montar
```

| Comando | O que faz |
|---|---|
| `git clone` | Baixa o repositório oficial do Prowler, só para ler a lista de verificações e padrões |
| `npm install` | Baixa os gráficos (D3) e a fonte usados na página |
| `npm run dados` | Junta os dados do Prowler com as traduções em português |
| `npm run montar` | Gera o `index.html`, que é o dashboard pronto |

No Windows, se `npm run dados` não encontrar o `python3`, use `python src/build.py ../prowler dados`.

Se você publicar uma cópia em outro endereço, troque o valor de `SITE` em `src/montar.cjs`. Ele define a imagem que aparece ao compartilhar o link.

| Caminho | Conteúdo |
|---|---|
| `index.html` | O dashboard pronto, em um único arquivo |
| `src/build.py` | Lê o repositório do Prowler e gera os dados |
| `src/pagina.html` | Textos, estilo e lógica da página |
| `src/montar.cjs` | Junta tudo no `index.html` |
| `src/traducoes/` | Textos em português |

## Contribuir

Encontrou um erro de tradução ou de conteúdo? Abra uma *issue* com o código da verificação, por exemplo `s3_bucket_public_access`.

## Autor e licença

Criado por Johnny Messias.

Distribuído sob a [licença Apache 2.0](LICENSE), a mesma do Prowler. Créditos e avisos em [AVISOS.md](AVISOS.md).
