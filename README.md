# AI Agent tutorial by OPENAI SDK and LangChain
we will be making an AI agent using OPENAI SDK.

# Key Points
- under the hood jo aapka <mark>create_agent</mark> hai vo aapke **langgraph** me he banta hai 
- we can use the dynamic model selection using the middleware of langchain where we can select which llm model we need to use based on the user input or based on the requirement of the user.
- The tool runtime is **hidden**  from the model so it did not expose the tool runtime to the model directly but it provides the context to the model indirectly using the tool runtime.
- the guardrails basically work on the 4 layers in / out of both model and agent.

# ToolRuntime 
so we have the context jo ke aapak immutable hota hai which means ke vo bas static data hota hai jo ke aapka model use krta hai<br/>
It has the various thing inside it which we can access via the single variable which is the **tool runtime**. <br/>
- **State** - Mutable data that flows through execution (e.g., messages, counters, custom fields)
- **Context** - Immutable configuration like user IDs, session details, or application-specific configuration
- **Store** - Persistent long-term memory across conversations
- **Stream Writer** - Stream custom updates as tools execute
- **Config** - RunnableConfig for the execution
- **Tool Call ID** - ID of the current tool call
<br>

As we know that agent state is mutable data that flows through execution like messages, counters, custom fields etc so we can just change the state as per the requirement using the ***Command***
<br>



