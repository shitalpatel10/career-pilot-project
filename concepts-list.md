# GenAI Concepts List

## RAG (Main Focus)

1. Document Loading (`PdfmuseLoader`, `PyPDFLoader`, `DirectoryLoader`)
   - In this project
      - `PdfmuseLoader` loads single resumes (`ats.py`, `mock_interview.py`)
      - `DirectoryLoader` + `PyPDFLoader` loads PDFs recursively (`ragimple.ipynb`)
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | PDF parsers | `PyMuPDFLoader`, `PDFPlumberLoader`, `UnstructuredPDFLoader` |
      | Complex layouts | multi-column text, tables, headers/footers, scanned OCR |
      | Multi-format | Markdown, HTML, DOCX, CSV, web scrapers (`WebBaseLoader`) |
      | Metadata | `source`, `page` tracking, custom metadata enrichment |

2. Text Splitting / Chunking (`RecursiveCharacterTextSplitter`)
   - In this project
      - Splits PDFs with `chunk_size=100`, `chunk_overlap=0` (`ragimple.ipynb`)
      - Outputs `Document` chunks for embedding
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | Splitters | `CharacterTextSplitter`, `TokenTextSplitter` (`tiktoken`), `MarkdownHeaderTextSplitter` |
      | Tuning | `chunk_size` vs. `chunk_overlap` trade-offs, `separators` priority |
      | Advanced chunking | `SemanticChunker`, `ParentDocumentRetriever` (small-to-big) |
      | Context preservation | prepending document title/section headers to every chunk |

3. Text Embeddings (`OpenAIEmbeddings`)
   - In this project
      - `OpenAIEmbeddings(model="text-embedding-3-small")` in `ragimple.ipynb`
      - Converts text chunks into vector representations
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | Fundamentals | vector dimensions, dense vs. sparse (BM25/TF-IDF) |
      | Similarity math | cosine similarity, dot product, L2 Euclidean distance |
      | Model choices | `text-embedding-3-large`, `dimensions` (Matryoshka), HuggingFace/BGE |
      | Efficiency | batch embedding, `CacheBackedEmbeddings`, quantization |

4. Vector Stores (`Chroma`)
   - In this project
      - `Chroma.from_documents(...)` indexes chunks in `ragimple.ipynb`
      - `similarity_search(..., k=10)` queries top matches
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | Persistence & CRUD | `persist_directory`, `add_documents()`, `delete()`, `collection_name` |
      | Indexing | HNSW (`ef_construction`, `M`), IVF, flat exact search |
      | Filtering | metadata `where` filters, `similarity_search_with_score()` |
      | Vector DBs | `FAISS` (local), `Qdrant`, `Pinecone`, `pgvector`, `Weaviate` |

5. Retrieval & RAG Pipeline (`as_retriever`)
   - In this project
      - `vector_store.as_retriever(search_kwargs={"k": 10})`
      - Feeds retrieved context into `prompt \| llm` for resume building
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | Search strategies | `search_type="mmr"` (`fetch_k`, `lambda_mult`), `similarity_score_threshold` |
      | Hybrid & rerank | BM25 + dense (`EnsembleRetriever`), Cohere/Cross-Encoder reranking |
      | Query transforms | `MultiQueryRetriever`, HyDE, query decomposition, self-querying |
      | RAG evaluation | RAGAS (faithfulness, answer relevance, context precision/recall) |

6. Advanced RAG Architectures (Next to Learn)
   - In this project
      - Currently uses basic single-step naive RAG (`ragimple.ipynb`)
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | Multi-representation | `MultiVectorRetriever` (summaries/hypothetical questions -> raw chunks) |
      | Contextual RAG | Contextual Retrieval (LLM-generated chunk context before embedding) |
      | Agentic & Corrective | CRAG (grade retrieved docs + web fallback), Self-RAG, Adaptive RAG |
      | Graph & Multimodal | GraphRAG (knowledge graphs + vector search), image/table RAG |

## Core LLM & Prompting

7. LLM Initialization (`ChatOpenAI`)
   - In this project
      - `ChatOpenAI(model="gpt-4.1-mini")` across all modules
      - Uses default temperature and synchronous `invoke()` calls
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | Sampling params | `temperature`, `top_p`, `frequency_penalty`, `presence_penalty`, `seed`, `stop` |
      | Output & context | `max_tokens`, `max_completion_tokens`, context window sizing |
      | Execution modes | `invoke()`, `ainvoke()`, `batch()`, `abatch()`, `stream()`, `astream()` |
      | Reliability | `max_retries`, `timeout`, `with_fallbacks()` across models |
      | Tokenization & cost | `tiktoken`, input vs. output pricing, `response_metadata` usage |
      | Models & endpoints | mini vs. flagship vs. reasoning, custom `base_url` (Ollama, vLLM) |
      | Caching | `InMemoryCache`, `SQLiteCache`, prompt caching |

8. Chat Message Roles (`SystemMessage`, `HumanMessage`, `AIMessage`)
   - In this project
      - Appends `HumanMessage` and AI replies to `chat_history`
      - Used in `mock/mock_interview.py` interview loop
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | Message types | `SystemMessage`, `HumanMessage`, `AIMessage`, `ToolMessage` |
      | Instruction hierarchy | system vs. developer vs. user priority, persona grounding |
      | Multi-turn mechanics | role tokens, message IDs, `content` blocks (text, image, tool) |
      | Context limits | token counting per turn, truncation risks in long chats |

9. Prompt Templates (`ChatPromptTemplate`)
   - In this project
      - Parameterizes `system` and `human` prompts
      - Variables: `all_doc`, `job_description`, `selected_role`, `result`
   - More to learn

      | Area | Topics to study |
      | --- | --- |
      | Template APIs | `from_messages()`, `from_template()`, `partial()` |
      | Prompting patterns | zero-shot, few-shot (`FewShotChatMessagePromptTemplate`), CoT |
      | Output control | delimiters, XML/Markdown tags, negative constraints |
      | Safety & ops | prompt injection defense, prompt versioning & A/B testing |

10. Conversation Memory (`MessagesPlaceholder`)
    - In this project
       - `MessagesPlaceholder("chat_history")` injects prior turns
       - Drives the 5-question loop in `mock/mock_interview.py`
    - More to learn

       | Area | Topics to study |
       | --- | --- |
       | Windowing | `trim_messages()`, `max_tokens` & `strategy="last"` |
       | Compression | summary memory, running summary + recent window |
       | Session storage | `RunnableWithMessageHistory`, Redis/SQLite/Postgres chat stores |
       | State persistence | `langgraph-checkpoint`, `thread_id` multi-user isolation |

11. LCEL Chains (Pipe Operator `|`)
    - In this project
       - `prompt \| llm` and `prompt \| llm.with_structured_output(...)`
       - `{"result": retriever} \| prompt \| llm` in `ragimple.ipynb`
    - More to learn

       | Area | Topics to study |
       | --- | --- |
       | Runnable primitives | `RunnablePassthrough`, `RunnableParallel`, `RunnableLambda` |
       | Output parsers | `StrOutputParser`, `JsonOutputParser`, `PydanticOutputParser` |
       | Execution & streaming | `.batch()`, `.stream()`, `.astream_events()` |
       | Resilience | `.with_retry()`, `.with_fallbacks()`, `configurable_fields` |

12. Structured Outputs (`Pydantic` & `with_structured_output`)
    - In this project
       - `Parameters`, `BulletFix` (`ats.py`), `Resume_feedback` (`mock_interview.py`)
       - Enforces typed JSON via `BaseModel` and `Field`
    - More to learn

       | Area | Topics to study |
       | --- | --- |
       | Extraction modes | `method="json_schema"` (strict) vs. `function_calling` |
       | Pydantic modeling | nested models, `Literal`, `Enum`, `Optional`, `Field` descriptions |
       | Validation | `@field_validator`, `@model_validator`, `include_raw=True` |
       | Error handling | `OutputParserException`, retry parsers, partial JSON streaming |

## Next to Learn (Agents, Eval & Production)

13. Tool / Function Calling
    - In this project
       - Not yet implemented (used implicitly by `with_structured_output`)
       - No external API or database tool calls yet
    - More to learn

       | Area | Topics to study |
       | --- | --- |
       | Tool definition | `@tool` decorator, `StructuredTool`, `args_schema` with Pydantic |
       | Binding & routing | `llm.bind_tools(...)`, `tool_choice` (`auto`, `required`, specific) |
       | Execution loop | parsing `response.tool_calls`, returning `ToolMessage` |
       | Advanced | parallel tool calls, `InjectedToolArg`, MCP (Model Context Protocol) |

14. Stateful Agents & Workflows (`LangGraph`)
    - In this project
       - `langgraph` is in `requirements.txt` but unused
       - `mock_interview.py` currently uses a manual `while` loop
    - More to learn

       | Area | Topics to study |
       | --- | --- |
       | Graph primitives | `StateGraph`, `TypedDict` state, `add_messages` reducer |
       | Control flow | nodes, edges, `add_conditional_edges()`, `START` / `END` |
       | Agent patterns | ReAct (`create_react_agent`), `ToolNode`, reflection/self-correction |
       | Production features | `interrupt()` (human-in-the-loop), `MemorySaver`/Postgres checkpointer, subgraphs |

15. Observability & Evaluation (`LangSmith`)
    - In this project
       - `langsmith` is in `requirements.txt` but unconfigured
       - No automated prompt or RAG evaluation yet
    - More to learn

       | Area | Topics to study |
       | --- | --- |
       | Tracing | `LANGSMITH_TRACING=true`, `@traceable`, run trees, latency & token breakdown |
       | Datasets | creating golden test sets from production runs |
       | Evaluators | exact match, regex, LLM-as-a-judge, pairwise comparisons |
       | Monitoring | feedback scores, cost alerts, regression testing in CI |

16. Production Serving & Guardrails
    - In this project
       - Runs as a synchronous CLI (`main.py` with `input()`)
       - No input/output validation beyond Pydantic schemas
    - More to learn

       | Area | Topics to study |
       | --- | --- |
       | API serving | `FastAPI` + `uvicorn`, SSE token streaming, WebSockets, LangServe |
       | Guardrails | input/output moderation, PII redaction, hallucination checks |
       | Performance | async concurrency (`asyncio`), semantic caching, rate limiting |
       | Deployment | Dockerizing, env secrets, graceful fallbacks & circuit breakers |
