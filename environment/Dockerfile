FROM python:3.11-slim

WORKDIR /workspace

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    jq \
    && rm -rf /var/lib/apt/lists/*

# Python deps for the agent and verifier
RUN pip install --no-cache-dir \
    openai==1.30.1 \
    anthropic==0.28.0 \
    requests==2.31.0 \
    tiktoken==0.7.0

# Working directories used by Harbor
RUN mkdir -p /logs/agent /logs/verifier /input_artifacts/papers

# Copy input papers into the container at build time
COPY input_artifacts/papers/ /input_artifacts/papers/

CMD ["/bin/bash"]
