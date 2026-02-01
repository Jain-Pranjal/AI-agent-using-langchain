# yeha vala piyush garg ka he hai just me langchain se seekh rha hu


# AI Agent tutorial by OPENAI SDK and LangChain
we will be making an AI agent using OPENAI SDK.

# Key Points
- under the hood jo aapka <mark>create_agent</mark> hai vo aapke **langgraph** me he banta hai 
- we can use the dynamic model selection using the middleware of langchain where we can select which llm model we need to use based on the user input or based on the requirement of the user.
- The tool runtime is **hidden**  from the model so it did not expose the tool runtime to the model directly but it provides the context to the model indirectly using the tool runtime.
- the guardrails basically work on the 4 layers in / out of both model and agent.

- both the
```bash
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore # for persistent storage
```
these are used to store the data TEMP in RAM . Store actually store in "KEY":"VALUE" format in the memory and checkpointer store the whole data of the agent state in the memory as a whole. If we want to persist the data permanently we can use any database as well instead of RAM. ***PostgresSaver / PostgresStore***

w
# ToolRuntime 
so we have the context jo ke aapak immutable hota hai which means ke vo bas static data hota hai jo ke aapka model use krta hai<br/>
It has the various thing inside it which we can access via the single variable which is the **tool runtime**. <br/>
- **State** - Mutable data that flows through execution (e.g., messages, counters, custom fields)
- **Context** - Immutable configuration like user IDs, session details, or application-specific configuration
- **Store** - Persistent long-term memory across conversations
- **Stream Writer** - Stream custom updates as tools execute
- **Config** - RunnableConfig for the execution
- **Tool Call ID** - ID of the current tool call

### basically the tool runtime store these things in it 
┌────────────────────────────────────────────────────────────┐
│              ToolRuntime (Tool को दिया जाता है)             │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  1. STATE (Dynamic - बदलता रहता है)                         │
│     ├─ messages: पूरी conversation history                │
│     ├─ custom_field: अलग-अलग values                       │
│     └─ agent-specific data                               │
│                                                            │
│  2. CONTEXT (Static - नहीं बदलता)                         │
│     ├─ user_id: "user-123"                               │
│     ├─ session_id: "session-456"                         │
│     └─ runtime configuration                             │
│                                                            │
│  3. STORE (Persistent - database में save)                │
│     ├─ user preferences                                  │
│     ├─ user history                                      │
│     └─ long-term memory                                  │
│                                                            │
└────────────────────────────────────────────────────────────┘


<br>

As we know that agent state is mutable data that flows through execution like messages, counters, custom fields etc so we can just change the state as per the requirement using the ***Command***
<br>

# AgentState 
this state actaullly hold the mutable data that flows through the execution like messages, counters, custom fields etc<br/>
| Field          | Purpose                                                               |
| -------------- | --------------------------------------------------------------------- |
| **messages**   | Conversation message list (system + user + assistant + tool messages) |
| **sender**     | Kis step ne last message bheja (agent/tool)                           |
| **tool_calls** | Model ne kaunse tools invoke kiye                                     |
| **interrupt**  | HITL (Human-in-the-loop) me interrupt metadata                        |
| **final**      | Final output flag                                                     |
| **next**       | Next step pointer in graph                                            |
| **error**      | Agar tool/model error aaye                                            |



<br>

# MCP
how can we connect to the MCP
- Client side: use **langchain-mcp-adapters** (or @langchain/mcp-adapters in JS) to connect to MCP servers, call **get_tools()** or load_mcp_tools(session) and pass the returned tools to **create_agent**.
- Server side: you can deploy your agent/graph and LangGraph can expose /mcp so other MCP clients can call your agent as a tool.
- Sessions: MultiServerMCPClient is stateless by default; use client.session()/ClientSession for stateful interactions across multiple tool calls.
- The actual connection and tool discovery happen when you call ***get_tools()***





 -->

