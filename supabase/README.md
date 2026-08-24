# Migrações do Supabase

Antes de iniciar a API atualizada, execute no SQL Editor do Supabase a migração
`migrations/202608240001_carteira_metas.sql`.

Ela cria a carteira compartilhada, o histórico de movimentações e as funções
transacionais de depósito, retirada e compra. Os valores já acumulados em
`metas.valor_atual` são somados e transferidos para a carteira durante a migração.
