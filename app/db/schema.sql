CREATE TABLE IF NOT EXISTS documents(
    id uuid PRIMARY KEY,
    tenant_id text NOT NULL,
    title text NOT NULL, 
    owner_subject text NOT NULL, 
    allowed_groups text[] NOT NULL,
    s3_key text NOT NULL UNIQUE,
    status text NOT NULL CHECK( status IN ('pending', 'processing', 'ready', 'failed', 'retired')),
    current_version integer NOT NULL DEFAULT 1,
    created_at timestamptz NOT NULL  DEFAULT now()
);


CREATE INDEX IF NOT EXISTS documents_tenant_status_idx
ON documents (tenant_id, status);


CREATE TABLE IF NOT EXISTS feedbacks (
    id uuid PRIMARY KEY,
    tenant_id text NOT NULL,
    actor text NOT NULL,
    rating integer NOT NULL CHECK (rating BETWEEN -1 AND 1),
    note text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);


CREATE TABLE IF NOT EXISTS audit_events (
    id uuid PRIMARY KEY,
    actor text NOT NULL,
    tenant_id text NOT NULL,
    action text NOT NULL,
    details jsonb NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS audit_events_tenant_created_at_idx
ON audit_events (tenant_id, created_at DESC);


CREATE TABLE IF NOT EXISTS approvals (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id text NOT NULL,
    requester text NOT NULL,
    question text NOT NULL,
    status text NOT NULL DEFAULT 'pending',
    reviewer text,
    created_at timestamptz NOT NULL DEFAULT now(),
    reviewed_at timestamptz
);

CREATE INDEX IF NOT EXISTS approvals_tenant_status_idx
ON approvals (tenant_id, status);


CREATE TABLE IF NOT EXISTS chat_messages (
    id uuid PRIMARY KEY,
    tenant_id text NOT NULL,
    conversation_id uuid NOT NULL,
    role text NOT NULL CHECK (role IN ('user', 'assistant')),
    content text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);