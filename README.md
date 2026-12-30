# Prowler em português, para AWS e Azure

Um dashboard interativo para quem quer avaliar a segurança de uma nuvem com o [Prowler](https://github.com/prowler-cloud/prowler), ferramenta de código aberto, e prefere ler em português.

**[Abrir o dashboard](https://github.com/PowerCyberSec/dashboard-prowler/)**

![Tela inicial do dashboard](imagens/inicio.png)

> Projeto independente e não oficial, baseado no Prowler 5.55.0. Ele explica o que a ferramenta verifica. Não acessa nenhuma nuvem e não mostra resultados do seu ambiente.

## O que você encontra

- **Guia de execução**, do acesso à limpeza, com caminhos separados para laboratório e empresa, em AWS e Azure.
- **897 verificações** (687 de AWS e 210 de Azure), cada uma com o que é conferido, o risco e o que fazer.
- **76 padrões mapeados**, como CIS, ISO 27001, NIST e PCI DSS, com a parcela que o Prowler verifica sozinho.
- **Filtros** por nuvem, severidade, serviço, categoria e padrão, com o comando do Prowler pronto para copiar.
- **Explicação do ThreatScore**, a pontuação do próprio Prowler.

![Lista de verificações](imagens/verificacoes.png)

## Como usar

Abra o link acima ou baixe o arquivo [`index.html`](index.html) e abra no navegador. Ele funciona sem internet e sem instalação. Os filtros e o progresso do guia ficam só no seu navegador.

## Limites

- As traduções são próprias, resumidas e não oficiais. O texto original em inglês está em cada ficha.
- Os comandos do Prowler foram conferidos na CLI 5.55.0. Os que dependem de uma conta AWS ou Azure não foram executados em uma nuvem real. Teste primeiro em laboratório.
- Os textos de padrões com direitos autorais não são reproduzidos. Veja [AVISOS.md](AVISOS.md).
- Ter um requisito coberto por uma verificação não significa estar em conformidade com o padrão.

## Como gerar o arquivo

Você precisa de Python 3.10 ou superior, Node.js 18 ou superior e Git.

```bash
git clone --depth 1 --branch 5.55.0 https://github.com/prowler-cloud/prowler ../prowler
npm install
npm run dados
SITE_URL=https://github.com/PowerCyberSec/dashboard-prowler/ npm run montar
```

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
