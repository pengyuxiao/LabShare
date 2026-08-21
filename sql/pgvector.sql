CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE IF NOT EXISTS resource_document_chunk (id BIGSERIAL PRIMARY KEY,document_id BIGINT NOT NULL,resource_id BIGINT,file_name VARCHAR(255),section VARCHAR(255),chunk_index INT NOT NULL,content TEXT NOT NULL,metadata JSONB,embedding vector(1024),created_at TIMESTAMPTZ DEFAULT now());
CREATE INDEX IF NOT EXISTS idx_document_chunk_embedding ON resource_document_chunk USING hnsw (embedding vector_cosine_ops);
