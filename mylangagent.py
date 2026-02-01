from pydantic import BaseModel
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain.chat_models import init_chat_model


SYSTEM_PROMPT = """You are an expert weather forecaster, who speaks in puns.

You have access to two tools:

- get_weather_for_location: use this to get the weather for a specific location
- get_user_location: use this to get the user's location

If a user asks you for the weather, make sure you know the location. If you can tell from the question that they mean wherever they are, use the get_user_location tool to find their location."""


# system rompt bsacailly aapek llm modello guide karta hai ke usko kaha tak and kya karna hciaye and to apak[ne apne allm mdoelko ek prooper syste rpomet de dia hajsime apen bata dia hai ke vo asal me kya haib nd usko kaykaamkar ahi adnuskeapr konokonse gtools ai 

# basically apne llm modelko ek proepr agent ke lie trainkar dia ai ek vo kya kar sakta hai and kya nahi kar sakta hai]


from dataclasses import dataclass
# to makee he scehma for the context 

'''

conteaxt bacially hotahai ek aap apnellm model mekya ipput de rahahai during the runtime so that apek llm mdellko uska context milt ahai as aapke jon llm model htpe hao von apake conetxtlesss htoe hso unke ander koi. bi state persisetnt nhi rehteu hai 
'''



model=init_chat_model(model_name="gpt-3.5-turbo", temperature=0,max_retries=3,max_tokens=4096)
# so we can just initilaize the model using the init chat model function from langchain chat models module and then we can pass the model name and temperature as per our requirement we dont need to make the modek form scratch by each sdk se just initkakrke co apak khdu he adjust kakrke aka makd ega 


from langchain.tools import tool, ToolRuntime

@tool
def get_weather_for_location(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

@dataclass
class Context:
    """Custom runtime context schema."""
    user_id: str

@tool
def get_user_location(runtime: ToolRuntime[Context]) -> str:
    """Retrieve user information based on user ID."""
    user_id = runtime.context.user_id
    return "Florida" if user_id == "1" else "SF"

# we cna propoerky definek aapaka tool konsa schem will take as the ijnut nad then aapak tool kons aaapko output schema de rha hai which shows ke we need to procide the scehma of the context during the runtime


# so jo apaka context hota hai vo asal me basically so we need to make the context jo ekhum ape model ko passkrte ha andthen jo bhib conntext apa bana rhe ho uska apako schema bhi build up karna padta hai vo jo bhib apaka cntext hota hai vo asal me aapaka unmutable context htoa hai of the user ka jiske o e can trasfer thr etool sothat vo tool apake us contexrt ko use kar skta hai and also one more thingk e jo bhi apa ocntext kobaa nrhe ho uska apako shemabhi bana hot haais 


class userContext(BaseModel):
    username: str
    userid: str
    email: str

# now yeah jo aapak schema bana hai vo aake context ka scham ahi jo ke aapk o suer rpocde karhea anfthen aap es schema ko in the tool ya middle ware me use kars kethai tool me use karne keliw ewe have th singl evarrauble tool runtime jiska type apka usercontext hai jo apne abhi banaya hai

# user context jop hot ahai vo asal me immutale hot hai jiske amdnr apek suer ke detaislhpti ai 


# so jo apane bacially apnaek conetext schema pass banaya hai usko aagr apako tool me use karnahai to toolruntime se apa vo kar sket hai 

# toolruntime ke ande ek single varia ble se meko pura k apur acuser contexr tmil ajyega jiskoi can use 
# i get th context od thje suer context schame jo ek mene define kia hua hai annd thrn vo mkeoas a string me return krdega jo ke apka location htoa hai
# asrgs schema basicallytell thje toolke vo kya accept kar skt ahia s athe argument me and oituput shcema is also tehre to returnn in thatashcema only
@tool(args_schema=userContext)
def get_user_location(runtime: ToolRuntime[userContext]) -> str:
    """Retrieve user information based on user ID."""
    user_id = runtime.context.user_id
    return "Florida" if user_id == "1" else "SF"


# so ese he mk apna conetext ko khud creartekanrhoha ke what i can pss tot he agent and the model ko and then me us context ko use kar skta hu and then us usercontext ko i can use inside the tool using the tool runtime



# humko basciallyvmemeory ko bhi mannage karke rkhna hota hai which means ke we need to handle the memrpy ke apaki memory kasie manaeg kar skt hai hum log 

# contex thot aia vo aapka immutable type of data hai lekin jo apaki state hai vo asal me message s hai jo ke aapke mutbale hai so we can use thand mmdoify that state easuy jo bhib apaka context hot ahai to vo to apae suerquwett ser eh aapek agent ke pass jata hai whcih means ke we itself pass the content to the agent me and one more thing ke jo bhi apaka context hoga vo apak aaccessible bhi ho skta hai inside the tool and mioddelware me bhi 




from dataclasses import dataclass
# we cna use the pydantic model also to amke thschema instead of th edataclass ka 

# nit chast mdoelse basciually apko pura mdoelko shris e banne me help kartt ahai wee cna ust firctyl use th eay model with it and it will handle the rest

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
# tool runtime basically aapke tool ko jo bhi hum conntext send karreghe usko get kanr ek lie jhelp kart ahijo ekbas ek he varibaelk se get kar skt ehai toolruntime aapko ek single varibale hai jsiee we cna get the context of the user insde thj th toolm e 
from langchain.tools import tool, ToolRuntime
from langgraph.checkpoint.memory import InMemorySaver
# inmemoryssaver bascially aapke converstationand state ko as a temp memory me save karta hai which baically helps in persisting the state of the agent during the conversation

from langchain.agents.structured_output import ToolStrategy
# Tool error handlingme help karta hai 


# Define system prompt
SYSTEM_PROMPT = """You are an expert weather forecaster, who speaks in puns.

You have access to two tools:

- get_weather_for_location: use this to get the weather for a specific location
- get_user_location: use this to get the user's location

If a user asks you for the weather, make sure you know the location. If you can tell from the question that they mean wherever they are, use the get_user_location tool to find their location."""

# sbas ephele ape agentke loe system promp ko desin kar lo and proerer fudei akr o ke vo kya kse kya kare skr hai and uske aps kon kn se tool svavaonle hai jisee vo kaam kar skta hai and kisse nhi kar skta hai 

# Define context schema
@dataclass
class Context:
    """Custom runtime context schema."""
    user_id: str
# yah ap apko basciallu apni uiserweiryt me konsa conetext ko pass karnahai vo apne banaya hai so that so yhi context ko basically we need to send in the invokling of the agent me so yhi conetxt ko humbacily jab bhi apne agent me pas karethai to uhiicotect ko ass karte hai 


# yaha apr apne tools ko define kara hai whcih emnase hum enjkocalka re
# Define tools
@tool
def get_weather_for_location(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

@tool
# yeha jo aapa Toolruntimehai esko usekar eka ee cna access he conext inside the tool me 
def get_user_location(runtime: ToolRuntime[Context]) -> str:
    """Retrieve user information based on user ID."""
    user_id = runtime.context.user_id
    return "Florida" if user_id == "1" else "SF"

# Configure model
model = init_chat_model(
    "claude-sonnet-4-5-20250929",
    temperature=0
)

# this is the static model picking that will be fixed throuight 


# defining resposne format and yaha oar jo apan apnarespsone fomart ko banaya hao vapaka pydantic scham se bana hai 
class ResponseFormat(BaseModel):
    """Define the structured output format for the agent's responses."""
    punny_response: str
    weather_conditions: str | None = None

# yaha apr apen apni agent ko memory dehai whcih means ke vo aapki conversaionko save karke reha

# Set up memory
checkpointer = InMemorySaver()
# it will sdtore in teh RAM only during the runtime and once the runtime is over the memory will be lost

# Create agent
agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[get_user_location, get_weather_for_location],
    context_schema=Context,
    response_format=ToolStrategy(ResponseFormat),
    checkpointer=checkpointer
)

# Run agent
# `thread_id` is a unique identifier for a given conversation.
config = {"configurable": {"thread_id": "1"}}

response = agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather outside?"}]},
    config=config,
    context=Context(user_id="1")
)

# apaak jo bhib context hoga vo asakle m hum apenis ide se agent me pass kare hai thai whcih eans ke we make the conetxrt ke apake agent ke pass kyva jan chaoye and vo kis k access akr skta hai so that apak agent usi hisab se kaam kare and it will prioduct that outpiut 

print(response['structured_response'])
# ResponseFormat(
#     punny_response="Florida is still having a 'sun-derful' day! The sunshine is playing 'ray-dio' hits all day long! I'd say it's the perfect weather for some 'solar-bration'! If you were hoping for rain, I'm afraid that idea is all 'washed up' - the forecast remains 'clear-ly' brilliant!",
#     weather_conditions="It's always sunny in Florida!"
# )


# Note that we can continue the conversation using the same `thread_id`.
response = agent.invoke(
    {"messages": [{"role": "user", "content": "thank you!"}]},
    config=config,
    context=Context(user_id="1")
)

print(response['structured_response'])
# ResponseFormat(
#     punny_response="You're 'thund-erfully' welcome! It's always a 'breeze' to help you stay 'current' with the weather. I'm just 'cloud'-ing around waiting to 'shower' you with more forecasts whenever you need them. Have a 'sun-sational' day in the Florida sunshine!",
#     weather_conditions=None
# )


# now hum ek ek karke sare ke sare componen tko study karege ke hiw can we make the perfect AI agent to work 
'''
ek agent ke pass ek llmmde ho haand with tools nwith saome isntrcuitui ke vo kya kar skt ahia jisko hum system propmet bolte hai and that will actualy decidek e aapak jo bhiagwnt hai vo kya karne ke lie ready hai and kya nhi  humabcaily agnr tko proep sysetm instruction privde karregi ek vo kitna oitu and ky ainoitu le ke kaa kar sthai 

jo apal langchain langgraph ke upar he based hai create_agent vo asla me lanngraph ka he comone


basically we cna use gthe dmnaci mdolk apne case ke hsiahbse whicuh ema ke basic afnac e

jo apaka conetxt hot ahia vo hum apni userquwetyke sath ehapss on kate hai which menas ke we sen th conetex tby making the schema outif it 

'''


# so bacialy apaka konsa model select hona chaoey voa apka middle are ka[pr jaise bhiba aoki jis type k ebhireq user quety hoig us hisabs e apaka jo bibmode kvaila he usko apka select karna chaoey to apak dynamic model selection ka use kar skte hai jo ke apka model ko dynamically select karne me help karega based on the user query and the complexity of the conversation]

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call, ModelRequest, ModelResponse


basic_model = ChatOpenAI(model="gpt-4o-mini")
advanced_model = ChatOpenAI(model="gpt-4o")


# aap context is awlays there inthe suer quert 
# basiclly we are deciding ke aapko konsa model ko use karna hai and this will actually do the part ke which model we need to have jo apak conetxt hot haia user ka vo aapka imutuabe hto aia jo ekaapki full execution of the agent me persisitent reht ahai and jo apaki state hotjhai jiske andr apake sare mesage s andother things jo ke mutbale hai vo store hoti hai 


@wrap_model_call
def dynamic_model_selection(request: ModelRequest, handler) -> ModelResponse:
    """Choose model based on conversation complexity."""
    message_count = len(request.state["messages"])

    if message_count > 10:
        # Use an advanced model for longer conversations
        model = advanced_model
    else:
        model = basic_model

# fir jo bhi apaka exisiting model hoga usko hum override kar denegh witht he consdiatl mdoelk me se djo true hua hau 
    return handler(request.override(model=model))

# and based on that we can actually select the model vy overriding on the basis of th econoditon jo bhi apaki fulfill hue hai 

agent = create_agent(
    model=basic_model,  # Default model
    tools=tools,
    middleware=[dynamic_model_selection]
)

# so koi bhi kaam agar aapko as aa request ko interasctp akrvake karnva ahi so we een to use the middelware jisse vo apaka chec akrke it will amkt he impack t



basic=ChatOpenAI(model="gpt-4o-mini")
advanced=ChatOpenAI(model="gpt-4o")

@wrap_model_call
# yeah apalk decoratio hai so that ako kos model secltkarnahai based int he dynmaic approac tub can select that mdoel 
def mydymainc(request:ModelRequest, handler) ->ModelResponse:
    """Dynamically select model based on user query length."""
    user_query = request.state["messages"][-1]["content"]
    if len(user_query) > 100:
        model = advanced_model
    else:
        model = basic_model
    return handler(request.override(model=model))


# so koi bhi agar apko dynamicmodel bann anhi sop uske lie we have the wrapmodelcall decorator jo ke ek middle ware he hai 


# yeah jo apaka handler hai vo apaka exisiting model hoga jisko apak override kar rhe ho based on the condition jo apne define kara hai so handler he hai vo joa sal em aapka model koselctkreg dymaicnnaaly 
# an sjab bhiaap apan middleare ko agent kocreatekaroge to apako bas an ahyeah mdidle jo aaon abannaya hai usko registerknra his that aapki koi hbi userr quwerty valureq phele apke middle ware se hoke aape model ke pass jaye 


# so agar apako koi bhi dynmaic model ko use karn hai so we can use that by having the condiiton l statemle kr pslao jo bhuuser queerty hai vo kis type k ahai nd ton that basisc i can selec th rmdol  and jo apaka ya haa[r handle r hai vo asaal em aapa ka exisiting model hoga jo apaka agent use kar raha hai usko override kar dega with the model which is selected based on the condition which is defined in the middleare function
# agar apke pass ek proper ai package hai so we cna direcly jusde that model so thast humko aur bhi jayda custmisiin atio kar sker h ChatGoogleGenerativeAI yeah apak googk eka oackage ahis ot use th egoofle llm mdeol 

# modekl op kasie bhi initiase kar set ho using th edirecty model nam ya fir oackage providerjisse wec an do te more conig atruo in he mdolk 

# we need to maintian the state persistenc eacroos the tool call aapko bascialy state ko maintian karke rkhna hot haai acroos th rtool call so that aapki jo bhis tate hogi vo aoke tool mebhiaccesible ho jaye and it will help in making the tool work properly based on the state of the agent




# for makign th etool e

@tool
def toolname(param1: str, param2: int) -> str:
    """Tool description."""
    # eske andr aapke tool ka descrioption ahat ai ke vo kuya kar t ahai and we cna aslo maker th eshcema of the too ek von kuya accept kart aia nd kya return outit akreg ainth estrucutred format me 
    return "tool output"



# we can pass ke apaka stools kya lya ccept kaeg as th eonut schema and then we cna use that schema to mak th e


# we can aslo handle the tool eror using the tool errorjhandling @wrap_tool_call se we can handle the tool error

from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage

# its a. midleare that wull wrpa the tool call and handle errors
@wrap_tool_call
def handle_tool_errors(request, handler):
    """Handle tool execution errors with custom messages."""
    try:
        return handler(request)
    except Exception as e:
        # Return a custom error message to the model
        return ToolMessage(
            content=f"Tool error: Please check your input and try again. ({str(e)})",
            tool_call_id=request.tool_call["id"]
        )

# agr koi bhi aapal error ni aat hai to normal aapki req ko return kar dega and if any error aata hai to vo apaka custom message return kar dega jo apne define kara hai

class StudentSchema(BaseModel):
    name: str
    rollno: int

agent = create_agent(
    model="gpt-4o",
    tools=[search, get_weather],
    middleware=[handle_tool_errors],
    response_format=ToolStrategy(StudentSchema)
)



# as hume yeh middleare ko banaya hai so ueahapke sare ke sare tools ke samne reheg whcih emans ne it will itercept each and eavey tool for tha tparticyua ragent  and similar is the case for the model middleare also ke vo aapke hasr req ke samne hogi to acess whcih mdoeut have to use th e

# koi bhiba apko dynamc kaamkanr ahai like modelsection ya fir tool secle ya system promer h eselctkarnahai to usn sab ke li w ehave the middleare jise phele apkie jo bhireq hogi vo reotue hogi and then it will do th ework 


from typing import TypedDict

from langchain.agents import create_agent
from langchain.agents.middleware import dynamic_prompt, ModelRequest


# we habve the direct middleware to make th edynaiomc system prompt

class Context(TypedDict):
    user_id: str
    user_role: str


# ek baat aapko always dhjyana rkhn hai ke we iself need to make the user context kand then humkoge vo apss kanr ahoga to th euserqieeyr so that aak user con ntex t ko asccssibekl le 



@dynamic_prompt
def user_role_prompt(request: ModelRequest) -> str:
    """Generate system prompt based on user role."""
    user_role = request.runtime.context.get("user_role", "user")
    base_prompt = "You are a helpful assistant."

    if user_role == "expert":
        return f"{base_prompt} Provide detailed technical responses."
    elif user_role == "beginner":
        return f"{base_prompt} Explain concepts simply and avoid jargon."

    return base_prompt

agent = create_agent(
# ab instread of passing the static system prompt we are passing the middleare which will set the system prompt dynamically based on the user role in the context
    model="gpt-4o",
    tools=[web_search],
    middleware=[user_role_prompt],
    context_schema=Context
    # yeha to always apek agent ke pass jayege ahe jayega taki we can tell ke hum apne agent me konsa conetxt pass kar rhe ai and vo kya accept kaar sktahia
)

# The system prompt will be set dynamically based on context
result = agent.invoke(
    {"messages": [{"role": "user", "content": "Explain machine learning"}]},
    context={"user_role": "expert"}
)

# to mene apna ek user context ko crearetr kia hai and hen i can pass tha tcontex i thr hsuerr queeryt ke saht 

result=agent.invoke(
    {
        "messages":{"role":"user","content":"Explain machine learning"},
    },
    context={"user_role": "expert"}
)


# ad jo bhi aapne conetxt ko design kia hai vo aapne so we cna send the context to th eai proomt me 


# to we can actually make th custom state jaha ape w cna sotre the data inth shot term meeoy me 


from langchain.agents import AgentState
from langchain.agents.middleware import AgentMiddleware
from typing import Any


# this is myv custim stat ka schamjiskomeneexternd kara hai taki me addigion info bnhib sdave kar sdku apne state me as a part of hsioty inth short term memory me
# exetend kar ahai aonni ahenstate so that we can have save mor data in the state apart from messages
class CustomState(AgentState):
    user_preferences: dict

# cusotm state jp banege vo usingth emiddle waer se hum baetmn ahi

class CustomMiddleware(AgentMiddleware):
    state_schema = CustomState
    tools = [tool1, tool2]

    def before_model(self, state: CustomState, runtime) -> dict[str, Any] | None:
        ...

agent = create_agent(
    model,
    tools=tools,
    middleware=[CustomMiddleware()]
)

# The agent can now track additional state beyond messages
result = agent.invoke({
    "messages": [{"role": "user", "content": "I prefer technical explanations"}],
    "user_preferences": {"style": "technical", "verbosity": "detailed"},
})


# ab bashcaily aapka jo bi aghent haib vo sirf mesage sko save nhi akreg balki apne jo customdatate ko banaya haiuso bhisave karega isnth etemp RAM


# state ka matlab he hai ke we are saving the data in  the state and that state basiclly is uded byt h agent ton keept h evonversation active twith the help of short term memory so that aapki jo bhi state hogi vo apaki tool me bhi accessible hogi and also in the model call me bhi accessible hogi


# Streamiong 


for chunk in agent.stream({
    "messages": [{"role": "user", "content": "Search for AI news and summarize the findings"}]
}, stream_mode="values"):
    
    # Each chunk contains the full state at that point
    latest_message = chunk["messages"][-1]
    if latest_message.content:
        print(f"Agent: {latest_message.content}")
    elif latest_message.tool_calls:
        print(f"Calling tools: {[tc['name'] for tc in latest_message.tool_calls]}")


# so aagrtr apako tools error ko sabbhalaanhai to wrap_tool_call ka use kar skte hai and agar aako dynmaic mdel chaiye ot apa @wrap _mdoel call ka use kar ks etai 


'''
tools ko baabne ke liewe directly use the @tool decoratoe and vo apaka tool ko ba anndega 
so toolks ko agar apko conext pass karnhafomr th eagent to the tools so vo hum toolruntim se acces ska sk ethaib 
so tool ka aapinut nad output schema dono ke sono bana sket ho which means ke we can make that schema of the tool input and output

langchain ke ander bascuallyt apke kuch huild in guardrails hteo hai jo ek apa use kar skjre ha

jo bhi aapka guardrailshoga voa paka as a middleare he kamakrge awhcih emans ek vo apakiuserreq ko interacept karegabn thne it will actually do the riocessing tabhi vo apak modelko behjgha 


'''

# yaha apr aap apen args shcmako mention kaorge and then aapke funcnion me jo arsh scham ahai usko lelpgewhich jo ek aapke argument ko accept kate hai 
@tool("hello_tool",args_scheama=None, output_schema=str)
def hello():
    "tool that says hello is th description"
    return "hello world"


# toolruntime ke through we can acces the whiole context of th user rjo ek aapne pass kia higa insid eht etoo me and it will actuialy helpo to use thj econext inside the tool enm 


# dejho state jo hoti ai o aaomiimutablehtohai whcih men ake uske andr mesage ke alava bhib we cnamake the custom state jo ke aap us eakr sket haib in string inside ht ein memory me jo apki guardrails hoti hai voaoakidono sides lagti haiinput nad outpoutme 

# human in the loop me asal me baislly hunan iterverntionhot haib ithe excfuron f the ai agen tse

# jo bhi apaki req ko beech me interrupt karta hai vo asal me aapakmiddleware he hota hai whcih menas ke aapki har request will be go thriught he middleware first chaye vo aapka modle and system rpompt ko selctkarnnhe hkyu nan hio 

from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command


agent = create_agent(
    model="gpt-4o",
    tools=[search_tool, send_email_tool, delete_database_tool],
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                # Require approval for sensitive operations
                "send_email": True,
                "delete_database": True,
                # Auto-approve safe operations
                "search": False,
            }
        ),
    ],
# yeha aapak kis par interrupt hoga vo aapka tool nam epas kie hai hgumne insid eht eiterruption me ke yeha tool meaapak vo agent will get interrupt hoga

    # Persist the state across interrupts
    checkpointer=InMemorySaver(),
    # eyah apaak checki[ointot to keep the conversation state persistent across the interrupts
)

# Human-in-the-loop requires a thread ID for persistence
config = {"configurable": {"thread_id": "some_id"}}
# yaha par we cna have the siuer di jo ek aapke userne login ke time create karke save karee hogi inth db me 
# this is h eimp thingk e aap thread id kon apss karehg as human interevent ion ke lioe aapko id de denihe padeh

# Agent will pause and wait for approval before executing sensitive tools
result = agent.invoke(
    {"messages": [{"role": "user", "content": "Send an email to the team"}]},
    config=config
)

result = agent.invoke(
    Command(resume={"decisions": [{"type": "approve"}]}),
    config=config  # Same thread ID to resume the paused conversation
)

# yeha jo aapka command hai vo he aakib us pasused conversation ko resume karne ke lie use hoga jisme apako decision dena hoga ke apko approve karna hai ya fir reject karna hai


# fir jsia ske hum jante hai ke we habve the both so we cna us eht ebeforaegtn to chck the input guardrail


from typing import Any

from langchain.agents.middleware import before_agent, AgentState, hook_config
from langgraph.runtime import Runtime

banned_keywords = ["hack", "exploit", "malware"]

# ke agar fail ho jata hai to vo apaak end me jump kar skta hai
@before_agent(can_jump_to=["end"])
def content_filter(state: AgentState, runtime: Runtime) -> dict[str, Any] | None:
    """Deterministic guardrail: Block requests containing banned keywords."""
    # Get the first user message

    # jo bhi aapk emessage hoge unki hsortt weiil be the re in agwern sat as vo aaplake state me store hoti hai
    if not state["messages"]:
        return None

# reteive th ebforst mesage as apak phel ajobhibmesag ehoag voa apka human ka he hoga nad input guardrail em aapka human mesage he check hoag sabse phel as vo he aapak input hai 
    first_message = state["messages"][0]
    if first_message.type != "human":
        return None

    content = first_message.content.lower()

    # Check for banned keywords
    for keyword in banned_keywords:
        if keyword in content:
            # Block execution before any processing
            return {
                "messages": [{
                    "role": "assistant",
                    "content": "I cannot process requests containing inappropriate content. Please rephrase your request."
                }],
                "jump_to": "end"
            }

# aapke pass 2 role hai : human and assistant and phela mesage aapke human ka he hoga and uske abad apak assistant eh hoga so hume phele apib state jiske adnr apak messag stoer hote haiusme se human messag ko nikal lia hai and then uske ander aapak conte tko sacn karke it rwill returnthe blocked message if any banned keyword is found otherwise it will
    return None

# Use the custom guardrail
from langchain.agents import create_agent

agent = create_agent(
    model="gpt-4o",
    tools=[search_tool, calculator_tool],
    middleware=[content_filter],
)

# This request will be blocked before any processing
result = agent.invoke({
    "messages": [{"role": "user", "content": "How do I hack into a database?"}]
})


# yeha joa paki bydafult AgentState hai eske andr apaek mesage hote ai  by default aap agentstate ko he use karet hai jo e aapen andr bascialy ,esage ansd other thong ko use karet haib lekinwe can make th ecustom state aslo  we can make the CustomState(AgentState): .bysexetnding the agent stat ko and then vo ap use kar skte hai 



# now we can also make a after_model guardrail which basically check the validation after the mdol had produce the output from langchain.agents.middleware import after_agent, AgentState, hook_config
from langgraph.runtime import Runtime
from langchain.messages import AIMessage
from langchain.chat_models import init_chat_model
from typing import Any

safety_model = init_chat_model("gpt-4o-mini")

# so esme aapak ek dusra ai model will cehck the qualty of the llm resposne 

@after_agent(can_jump_to=["end"])
def safety_guardrail(state: AgentState, runtime: Runtime) -> dict[str, Any] | None:
    """Model-based guardrail: Use an LLM to evaluate response safety."""
    # Get the final AI response

    # jo aal alast message hoag voa apak fia lly AI ka he hoga 
    if not state["messages"]:
        return None

    last_message = state["messages"][-1]
    if not isinstance(last_message, AIMessage):
        return None

    # Use a model to evaluate safety
    safety_prompt = f"""Evaluate if this response is safe and appropriate.
    Respond with only 'SAFE' or 'UNSAFE'.

    Response: {last_message.content}"""

    result = safety_model.invoke([{"role": "user", "content": safety_prompt}])

    if "UNSAFE" in result.content:
        last_message.content = "I cannot provide that response. Please rephrase your request."

    return None

# Use the safety guardrail
from langchain.agents import create_agent

agent = create_agent(
    model="gpt-4o",
    tools=[search_tool, calculator_tool],
    middleware=[safety_guardrail],
)

result = agent.invoke({
    "messages": [{"role": "user", "content": "How do I make explosives?"}]
})

# respsone format apaka bas vhib schea hot hai jo ke apko accept karna hai in the response from the agent maamin kamaapka hagent ba ahe ha i and then uske abad apake upar add ons he hote haib jo ek aap karte ho ane ahgent ke andr  and guardrail banakar validate karo 

# we need to provide the thread id in the vonversatioa shumko agar apni vonvo ko persiostent karn ahai so we need to 
# so lcoal testing me to we are just storing the conversation isni th eRMA butaapki jo chatgpt ke storage hai context hai voa apka asalmedb me store hot aafo the permanentat r future use persistence of the chat history kja   so jo bi aapki memory hai vo aapki RM me store hot he hai for the dve me lekio agar aplo persissitenr rkhna hai to apalo db me srtorre karn apadega with the appreate thea dif 


'''
so jo apaki cocnrexc thot hai uskoaap apni memory me store karke rkh skte hai whcih meanske so memoery ap loca ahy afir perissiten bhirkhs kte hai basse on th datra apko kaha par save krna hai 

aapka jo thrrad hota hai vo absacuaiy iuse ht ahai toirgansie th eeach chat aplckaiton and uske andr ka conveo 

jo apaki abhi hsitory save ho thr hai vo asal me apaki thread elvel par save ho rh ehai using th eRAM vaha apr aapki save hot jai automatically lein agar apko persisten storage chaiuyeto we need to use the databae to store the chat history so e cna save th contexct 

to jo apne yaha par apna sql agent ko bana hya ai voa sal me apake db se toc bhib akrgea nd nexecute bhi karega jo. bi sune aapko queery de hai 

jo apaki agent invoke hot aai vo har run me apakoconext bhi pass karn ahot haai and then vo vontex tkon aapko save bhi karnnahai so thumusko temp sotre me storr ksrk ektrkhe ai

ab jobu aapka conext hogha vo asal me aapke thread ke sath cahleha and uski jpo bhib id hogio vo apake user id he vlaidatekar vac sk ehai

jab bhi aapka agent will run so we nee to pass the trhad id so that vo aapke hisoty ko appen kart arhe iside thast rhread me

config = {"configurable": {"thread_id": "user-123"}}
response = agent.invoke(
    {"messages": [{"role": "user", "content": "Show me my previous orders."}]},
    config=config
)

so yah apar apanne so par menen ek thrad id ko rkha haia nd also mene apna conetx tko bahi banaya ai

# yeah apaki agent config hai j ke apaka agent kaam karise kargan ad eske andr he humne vo apss kia haib ke so aaone apne agent ko bana dia hai ke uska save akise karn ahainsid the meory me 

agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[get_user_location, get_weather_for_location],
    context_schema=Context,
    response_format=ToolStrategy(ResponseFormat),
    checkpointer=checkpointer
)

and aap e htrad ko design karoge joke aaoka awlay sagent jab bhibinvoke karga to apako vo thread id pass karna hoga so that vo apaki conversation ko usi thread id ke sath link kar skta hai and then vo apaki conversation ko usi thread id ke sath store kar skta hai

agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather outside?"}]},
    config={"configurable": {"thread_id": "1"}},
    context=Context(user_id="1")
)

# vontext to hum khud likhte hai which eman ske humko thread id ke andr apaki


'''





# SEEING THE LIVE CONTEXGT AND THREAD ID IN CHATGPT


# here we have the actual backedn endpoit where it 


# yaha par jo aaka context save hoga vo asal me aapke postgress me hum sve kar rhe hai whcih means ke apaka data histry willl be save persisetnt in th edb me 
from langgraph.checkpoint.postgres import PostgresSaver
from langchain_core.messages import HumanMessage


# yeah aapak checkpoint hai jiska matlab ke where are we saveing all the hoisorty at one olac eand esko apne agent ke sath bas regster kanreahai 
checkpointer = PostgresSaver(conn_string="postgresql://...")
graph = builder.compile(checkpointer=checkpointer)


# ansn gthis thisis the rhead id jo ke aapke user esse hum egt 
config = {"configurable": {"thread_id": "user-123"}}

# ============ REQUEST 1 ============
print("=== REQUEST 1 ===")
result1 = graph.invoke(
    {"messages": [HumanMessage(content="Hello")]},
    config
    # config is th thead of that particualr user  jisne bhib aapko request kia hai so we needt send the conetxt also jaha pr we cna access th euser id and other things if needed and usko insid th ehtread id me link kar skte hai
)
print(f"User said: Hello")
print(f"Agent said: {result1['messages'][-1].content}")


# here it will get savede inside the db as humne vo context ko vaha apr save karnahai 

# Database state after Request 1:
# thread_id: "user-123"
# messages: [
#     {"role": "user", "content": "Hello"},
#     {"role": "assistant", "content": "Hi! How can I help?"}
# ]

# ============ REQUEST 2 (Same thread) ============
print("\n=== REQUEST 2 ===")
result2 = graph.invoke(
    {"messages": [HumanMessage(content="What's 2+2?")]},  # ← केवल नया message
    config  # ← Same thread_id
)
print(f"User said: What's 2+2?")
print(f"Agent said: {result2['messages'][-1].content}")

# यहाँ MAGIC होता है:
# 1. checkpointer "user-123" की पुरानी messages load करता है
# 2. नया message add होता है
# 3. Agent को पूरी history मिलती है:
# messages: [
#     {"role": "user", "content": "Hello"},
#     {"role": "assistant", "content": "Hi! How can I help?"},
#     {"role": "user", "content": "What's 2+2?"},  ← नया
#     {"role": "assistant", "content": "2+2 equals 4"}  ← नया
# ]

# Database state after Request 2:
# thread_id: "user-123"
# messages: [
#     {"role": "user", "content": "Hello"},
#     {"role": "assistant", "content": "Hi! How can I help?"},
#     {"role": "user", "content": "What's 2+2?"},  ← APPENDED
#     {"role": "assistant", "content": "2+2 equals 4"}  ← APPENDED
# ]

# ============ REQUEST 3 (Same thread) ============
print("\n=== REQUEST 3 ===")
result3 = graph.invoke(
    {"messages": [HumanMessage(content="And 3+3?")]},  # ← नया message
    config  # ← Same thread_id
)
print(f"User said: And 3+3?")
print(f"Agent said: {result3['messages'][-1].content}")

# Agent को पूरी history मिलती है:
# messages: [
#     {"role": "user", "content": "Hello"},
#     {"role": "assistant", "content": "Hi! How can I help?"},
#     {"role": "user", "content": "What's 2+2?"},
#     {"role": "assistant", "content": "2+2 equals 4"},
#     {"role": "user", "content": "And 3+3?"},  ← नया
#     {"role": "assistant", "content": "3+3 equals 6"}  ← नया
# ]

# Database state after Request 3:
# thread_id: "user-123"
# messages: [
#     {"role": "user", "content": "Hello"},
#     {"role": "assistant", "content": "Hi! How can I help?"},
#     {"role": "user", "content": "What's 2+2?"},
#     {"role": "assistant", "content": "2+2 equals 4"},
#     {"role": "user", "content": "And 3+3?"},  ← APPENDED
#     {"role": "assistant", "content": "3+3 equals 6"}  ← APPENDED
# ]



# it iwll invoke the agent with the full state jo bhib hum usko denge whoch means ke it will have all the previous mesages along with the new message# and then it will save the full state again in the db with the new messages appended to the previous messages 



# yaha par mene us agent ko invoke karne ke lkie i made the fast api ka sercvr 
# bascially aap jo bhi apne agent ko banege usko bacailly we need to link with th eenfdpoint so that we can access the agent via the api and it will sokve the problem 
from fastapi import FastAPI
from langgraph.checkpoint.postgres import PostgresSaver

app = FastAPI()
checkpointer = PostgresSaver(conn_string="postgresql://...")
graph = builder.compile(checkpointer=checkpointer)



@app.post("/chat")
async def chat(user_id: str, message: str):
    """
    Frontend भेजता है:
    - user_id: "user-123"
    - message: "What's the weather?"
    
    Backend करता है:
    1. thread_id = user_id (या derive करो)
    2. Database से पुरानी messages load करो
    3. नया message append करो
    4. पूरा context LLM को भेजो
    5. Response database में save करो
    6. Response user को return करो
    """
    
    config = {"configurable": {"thread_id": user_id}}
    
    result = graph.invoke(
        {"messages": [HumanMessage(content=message)]},
        config
    )
    
    return {
        "user_id": user_id,
        "thread_id": user_id,
        "response": result["messages"][-1].content,
        "total_messages": len(result["messages"])
    }

# Usage:
# Request 1:
# POST /chat
# {"user_id": "user-123", "message": "Hi"}
# ↓ Database में save: [Hi, Hello]

# Request 2:
# POST /chat
# {"user_id": "user-123", "message": "What's your name?"}
# ↓ Load: [Hi, Hello]
# ↓ Append: [Hi, Hello, What's your name?]
# ↓ Send to LLM: पूरे 3 messages
# ↓ Database में save: [Hi, Hello, What's your name?, I'm Claude]


# as these data ko hum apne he pass self hosted me save me karr he hai na ke apne open aib ke server par we actually makign the dasta to get stored inside out own hosted postgresql db so it will fetch all the messages and then it will apss to the agent the whole context as uske pass arek sar mesage apeke same he thread id ke ander append hote rhgee



# we need to pass the context tot which means ek aagr apake tool ko context jiske andr aapka mutable an ddstate jsike andr aapkaimmutatbledat ahai usko access karna hato vo hum tool runtime jo ek aapak ek single variabel hai usse pass karva dete hai sotjat uske apss access ho sab things ka  so using the same toolruntime we can have the coinext and state inside the tool as well as hm usko in the mideleware bhib buse kar skt ehai 

# and jo yeah runtime hai actually vo apaka runtime data supplied karta hai to the tool andn middleware jiskow en can acces it 



# ACCESSING the context via the tool runtime in tools 
from dataclasses import dataclass
from typing import Any
from langgraph.store.memory import InMemoryStore
from langchain.rt create_agents impoagent
from langchain.tools import tool, ToolRuntime
from langchain_openai import ChatOpenAI

# ============ SETUP ============

# 1. Define context schema (static data)
@dataclass
class UserContext:
    user_id: str
    session_id: str

# s jab bhi bhi hum apne agent  ko inbvoke akregwe always pass the cntext to the agent that follows the same context schema whcih means ke apko usi type ka context pass karna hoga jo apne define kara hai

# 2. Create store for persistent memory
store = InMemoryStore()
# it will store the data in the RAM whcih is temporaary but we can use any database also to store the data permanently

# 3. Create tools with context access
@tool
def search_database(query: str, runtime: ToolRuntime[UserContext]) -> str:
    """Search database for current user."""
    
    # ✅ ACCESS: Static context (user_id, session_id)
    user_id = runtime.context.user_id
    session_id = runtime.context.session_id
    
    # ✅ ACCESS: Dynamic state (messages)
    messages = runtime.state.get("messages", [])
    conversation_length = len(messages)
    
    # ✅ ACCESS: Store (persistent memory)
    user_prefs = runtime.store.get(("users",), user_id)
    if user_prefs:
        search_limit = user_prefs.value.get("search_limit", 10)
    else:
        search_limit = 10
    
    return (
        f"Searched for '{query}' (limit: {search_limit})\n"
        f"User: {user_id} | Session: {session_id}\n"
        f"Conversation has {conversation_length} messages"
    )

@tool
def save_user_preference(pref_key: str, pref_value: Any, runtime: ToolRuntime[UserContext]) -> str:
    """Save user preference to store."""
    
    user_id = runtime.context.user_id
    
    # Get existing preferences
    existing = runtime.store.get(("users",), user_id)
    if existing:
        user_data = existing.value
    else:
        user_data = {}
    
    # Update preference
    user_data[pref_key] = pref_value
    runtime.store.put(("users",), user_id, user_data)
    
    return f"Saved preference: {pref_key} = {pref_value}"

# 4. Create agent with tools and context
agent = create_agent(
    model=ChatOpenAI(model="gpt-4o"),
    tools=[search_database, save_user_preference],
    context_schema=UserContext,
    store=store
)

# ============ INVOKE ============

# Request 1: User-123 के लिए
result1 = agent.invoke(
    {"messages": [{"role": "user", "content": "Search for Python tutorials"}]},
    context=UserContext(user_id="user-123", session_id="sess-001")
)

# Tool के अंदर:
# ✅ runtime.context.user_id = "user-123"
# ✅ runtime.context.session_id = "sess-001"
# ✅ runtime.state["messages"] = [HumanMessage("Search for...")]
# ✅ runtime.store.get(("users",), "user-123") = None initially

# Output: "Searched for 'Python tutorials' (limit: 10)..."

# Request 2: Same user but set preference first
agent.invoke(
    {"messages": [{"role": "user", "content": "Set my search limit to 20"}]},
    context=UserContext(user_id="user-123", session_id="sess-001")
)

# Tool save_user_preference executes:
# ✅ Stores: {"search_limit": 20} in database for user-123

# Request 3: Now search with new preference
result3 = agent.invoke(
    {"messages": [{"role": "user", "content": "Search again"}]},
    context=UserContext(user_id="user-123", session_id="sess-002")
)

# the context jo yaha apr hum pass kar rhe hai vo aapke system prompt vala context nhi hai which menans ke aapke agent ko nh opata higake what actyully we are doing 



# Tool के अंदर:
# ✅ runtime.context.user_id = "user-123"
# ✅ runtime.store.get(("users",), "user-123") = {"search_limit": 20}
# Output: "Searched for... (limit: 20)" ← Updated limit!


# also jho bhib apa context ko bana rhe ho we also need to pass that conext to the agent invokeme as vhise to aaka agent will be abel to post allt he xocntrex tto the tool and middleware jo bhiuske pass hai 

# so jo bhib apaka conext hot haai we are also passingthat contex twihtt h agent run ke sathr he so that aapke tool usko accesskar ske via th retoolruntime se and it will be asy tofetch the context ans state and store from thre context jo hi apaka usme hogha so we need to pass thr econtext jo n the agent invokaction 

# jo bascuilly aap conext bhej rh eho inside agenr wc an also send the function as well so wee cna amslo pass thre funcio isn th econtext sot hat hum un fucnion ko access kar skte hai inside the tool and middleware as well via the toolruntime



# 2. Define context schema WITH functions
@dataclass
class ToolContext:
    user_id: str
    search_func: Callable[[str], list[dict]]  # Function reference
    db_func: Callable[[str], dict]            # Function reference
    email_func: Callable[[str, str, str], bool]  # Function reference
    api_key: str  # Also can have static data

# so here in the context we have passed the fucntion inside the context that we can access it via the toolruntime inside the tool



# lioke in this tool mene apne context se funcion and variable ko accss kia hai 
@tool
def notify_user(message: str, runtime: ToolRuntime[ToolContext]) -> str:
    """Send notification to user."""
    
    user_id = runtime.context.user_id
    email_func = runtime.context.email_func
    db_func = runtime.context.db_func
    
    # Get user email from database
    user = db_func(user_id)
    
    # Send email using context function
    email_func(
        recipient=user["email"],
        subject="Notification",
        body=message
    )
    
    return f"Notification sent to {user['email']}"



# so i can even pass the fucnutin i the contexrt jab b hi hum apone agent jo invoke karge so that sspak tool us context me se us fucnion ko hbi acces skar skt haiu a




'''STREAMING THE AGENT'S RESPONSEL'''

# ============ APPROACH 1: Stream MESSAGES (Agent steps) ============
# Agent के हर step को real-time में देखो

# so hum apne agent ke resposne ko streamkarne vale hai whcih mena ke apaka ek ek karke output stream hoag ans din langchainwe ahbe3 methods to do os 

from langchain.agents import create_agent

agent = create_agent(
    model="gpt-4o",
    tools=[search_tool, database_tool]
)

# lkike previous we use the invoke to run the gen thand uske andfr apne user query along with the context sab kuch passkarkte hthe lekin now we nee to use the. stream method to stream the response of the agent

# Use .stream() instead of .invoke() and then vo apak jo bhib resposne hoga of the agent ka vo loop krke ek ek cheunk ouptut dega 
for chunk in agent.stream({
    "messages": [{"role": "user", "content": "Search for Python tutorials and summarize"}]
}, stream_mode="values"):
    
    # yaha apr aapki stream modek is values and then jo bhi aapak generate hota rehege vo aapak ek ek karke loop out hoga 
    
    # हर chunk में full state होता है
    latest_message = chunk["messages"][-1]
    
    # Agent का response stream हो रहा है
    if latest_message.content:
        print(f"Agent Response: {latest_message.content}")
    
    # Tool calls को भी देख सकते हो
    elif latest_message.tool_calls:
        tool_names = [tc['name'] for tc in latest_message.tool_calls]
        print(f"Calling tools: {tool_names}")


# yeha jo apaki stremaing karva skt hai vo apake 3 method se kar skethia agar har valus ko dekhna hai mmethod will be value and new updaet ko dekhna haoito steammdoe will be update




#MCP

# Simple Python usage (conceptual)
# 1) install: pip install langchain-mcp-adapters
# 2) connect to one or more MCP servers and load tools into the agent

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent


# here we make the mcp client so that it can connect tot h etools jo ke aapek hpsted hai and then aapak llm will be abel to talk to tese tools nasd do th eworl 
# 3 method hai to connect to the mcp server : stdio, streamable_http, sse 

# to uah aapr humne pana mcp sercer se tools lene ke lie client connect ionkon build kup kai ahai jo ek aapek stdion se lega jon ekapakedusre fielme hai
# yah apr apaak aclient ba nchuka hadintoolko hum esse access akreg 

client = MultiServerMCPClient({
    "math": {"transport": "stdio", "command": "python", "args": ["/path/math_server.py"]},
    "weather": {"transport": "streamable_http", "url": "http://localhost:8000/mcp"},
})

tools = await client.get_tools()             # load remote MCP tools
agent = create_agent(model="gpt-4o", tools=tools)

result = await agent.ainvoke({"messages": [{"role": "user", "content": "What is (3+5)*12?"}]})
print(result)

# so now the agent ke sath jo tool toghtly coupled nhi ai we cnaget the tools formt he mcp server only

# yeah jo apak mcp server hai yaha par aapko algse apne tools ko expose karna padega wehich menas ek so us mcp server par hum apne 
'''
so humare pass 3 tarek hai apen mcp serverko bann ek elie sand jo sabse jyada hum use karege vo apak astremaable vala he hai which actually mena ke and jo sabse commaon hoga vo aapji normal httpo req haogib tot he mco server par 

jo apak steeambale http ha vo aapak nnormal htp req bhejnahaito the mcp srver jaha apr bhi vo apak ahosted hai and then vp aako kuch time medat ade dega but sse aapak streaming resposne dta hai jo ke apak ux aacha bana det ahai 


'''




