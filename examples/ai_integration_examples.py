"""
AI & LLM Integration Examples
=============================
Examples for integrating with OpenAI, Anthropic Claude, and LangChain.
"""

import os
from typing import Optional

# =============================================================================
# 1. OpenAI Integration
# =============================================================================

def chat_with_openai(
    prompt: str,
    model: str = "gpt-4o",
    system_prompt: str = "You are a helpful assistant."
) -> str:
    """Chat with OpenAI models.
    
    Requires OPENAI_API_KEY environment variable.
    """
    from openai import OpenAI
    
    client = OpenAI()
    
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.choices[0].message.content


def generate_embeddings_openai(texts: list[str], model: str = "text-embedding-3-small") -> list:
    """Generate embeddings using OpenAI."""
    from openai import OpenAI
    
    client = OpenAI()
    
    response = client.embeddings.create(
        model=model,
        input=texts
    )
    
    return [item.embedding for item in response.data]


# =============================================================================
# 2. Anthropic Claude Integration
# =============================================================================

def chat_with_claude(
    prompt: str,
    model: str = "claude-sonnet-4-20250514",
    system_prompt: str = "You are a helpful assistant."
) -> str:
    """Chat with Anthropic Claude models.
    
    Requires ANTHROPIC_API_KEY environment variable.
    """
    import anthropic
    
    client = anthropic.Anthropic()
    
    response = client.messages.create(
        model=model,
        max_tokens=4096,
        system=system_prompt,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.content[0].text


# =============================================================================
# 3. LangChain Integration
# =============================================================================

def langchain_qa_over_documents(documents: list[str], question: str) -> str:
    """Answer questions over documents using LangChain."""
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    from langchain_openai import OpenAIEmbeddings, ChatOpenAI
    from langchain_community.vectorstores import FAISS
    from langchain.chains import RetrievalQA
    
    # Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    texts = text_splitter.create_documents(documents)
    
    # Create vector store
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(texts, embeddings)
    
    # Create QA chain
    llm = ChatOpenAI(model="gpt-4o")
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever()
    )
    
    return qa_chain.invoke(question)


def langchain_summarize(text: str) -> str:
    """Summarize text using LangChain."""
    from langchain_openai import ChatOpenAI
    from langchain.chains.summarize import load_summarize_chain
    from langchain.text_splitter import RecursiveCharacterTextSplitter
    from langchain.schema import Document
    
    # Split text if too long
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=4000,
        chunk_overlap=200
    )
    docs = [Document(page_content=chunk) for chunk in text_splitter.split_text(text)]
    
    # Create summarization chain
    llm = ChatOpenAI(model="gpt-4o")
    chain = load_summarize_chain(llm, chain_type="map_reduce")
    
    return chain.invoke(docs)


# =============================================================================
# 4. Token Counting
# =============================================================================

def count_tokens(text: str, model: str = "gpt-4o") -> int:
    """Count tokens for a given text and model."""
    import tiktoken
    
    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError:
        encoding = tiktoken.get_encoding("cl100k_base")
    
    return len(encoding.encode(text))


def truncate_to_tokens(text: str, max_tokens: int, model: str = "gpt-4o") -> str:
    """Truncate text to fit within token limit."""
    import tiktoken
    
    try:
        encoding = tiktoken.encoding_for_model(model)
    except KeyError:
        encoding = tiktoken.get_encoding("cl100k_base")
    
    tokens = encoding.encode(text)
    if len(tokens) <= max_tokens:
        return text
    
    truncated_tokens = tokens[:max_tokens]
    return encoding.decode(truncated_tokens)


# =============================================================================
# 5. Document Analysis with AI
# =============================================================================

def analyze_document_with_ai(
    document_text: str,
    analysis_type: str = "summary",
    model: str = "gpt-4o"
) -> str:
    """Analyze document using AI.
    
    analysis_type options:
    - summary: Generate a summary
    - key_points: Extract key points
    - entities: Extract named entities
    - questions: Generate questions about the document
    - translate: Translate to English
    """
    from openai import OpenAI
    
    prompts = {
        "summary": "Please provide a comprehensive summary of the following document:",
        "key_points": "Extract the key points from the following document as a bullet list:",
        "entities": "Extract all named entities (people, organizations, locations, dates, etc.) from the following document:",
        "questions": "Generate 5 important questions that could be asked about the following document:",
        "translate": "Translate the following document to English, preserving the original meaning:"
    }
    
    system_prompt = prompts.get(analysis_type, prompts["summary"])
    
    client = OpenAI()
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": document_text}
        ]
    )
    
    return response.choices[0].message.content


# =============================================================================
# 6. Batch Processing
# =============================================================================

def process_documents_batch(
    documents: list[str],
    analysis_type: str = "summary"
) -> list[str]:
    """Process multiple documents with AI."""
    results = []
    for doc in documents:
        result = analyze_document_with_ai(doc, analysis_type)
        results.append(result)
    return results


# =============================================================================
# Example Usage
# =============================================================================

if __name__ == "__main__":
    print("AI integration tools ready!")
    print("\nAvailable functions:")
    print("  - chat_with_openai(prompt)")
    print("  - chat_with_claude(prompt)")
    print("  - generate_embeddings_openai(texts)")
    print("  - langchain_qa_over_documents(documents, question)")
    print("  - langchain_summarize(text)")
    print("  - count_tokens(text)")
    print("  - analyze_document_with_ai(text, analysis_type)")
    print("\n⚠️  Requires API keys:")
    print("  export OPENAI_API_KEY='your-key'")
    print("  export ANTHROPIC_API_KEY='your-key'")
    print("\n✅ Ready for AI integration!")
