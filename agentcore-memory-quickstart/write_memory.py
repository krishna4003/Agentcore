'''from bedrock_agentcore.memory import MemorySessionManager

MEMORY_ID = "CustomerSupportSemantic-ktU47n8OQV"
REGION = "us-west-2"
ACTOR_ID = "User1"
SESSION_ID = "OrderSupportSession1"

session_manager = MemorySessionManager(
    memory_id=MEMORY_ID,
    region_name=REGION
)

session = session_manager.create_memory_session(
    actor_id=ACTOR_ID,
    session_id=SESSION_ID
)

print("Memory session created")

session.add_turns(
    messages=[
        {
            "role": "assistant",
            "content": "Hi, how can I help you today?"
        }
    ]
)

session.add_turns(
    messages=[
        {
            "role": "user",
            "content": "Hi, I am a new customer. I just made an order, but it hasn't arrived. The Order number is #35476"
        }
    ]
)

session.add_turns(
    messages=[
        {
            "role": "assistant",
            "content": "I'm sorry to hear that. Let me look up your order."
        }
    ]
)

print("Conversation events written to memory")

turns = session.get_last_k_turns(k=5)
for t in turns:
    print("Turn:", t)

records = session.search_long_term_memories(
    query="summarize the support issue",
    namespace_prefix="/",
    top_k=3
)

for r in records:
    print("Memory:", r) '''
    
from bedrock_agentcore.memory import MemorySessionManager
from bedrock_agentcore.memory.session import ConversationalMessage, MessageRole

MEMORY_ID = "CustomerSupportSemantic-ktU47n8OQV"
REGION = "us-west-2"
ACTOR_ID = "User1"
SESSION_ID = "OrderSupportSession1"

session_manager = MemorySessionManager(
    memory_id=MEMORY_ID,
    region_name=REGION
)

session = session_manager.create_memory_session(
    actor_id=ACTOR_ID,
    session_id=SESSION_ID
)

print("Memory session created")

# Assistant greeting
session.add_turns(
    messages=[
        ConversationalMessage(
            "Hi, how can I help you today?",
            MessageRole.ASSISTANT
        )
    ]
)

# User issue
session.add_turns(
    messages=[
        ConversationalMessage(
            "Hi, I am a new customer. I just made an order, but it hasn't arrived. The Order number is #35476",
            MessageRole.USER
        )
    ]
)

# Assistant response
session.add_turns(
    messages=[
        ConversationalMessage(
            "I'm sorry to hear that. Let me look up your order.",
            MessageRole.ASSISTANT
        )
    ]
)

print("Conversation events written to memory")

# Fetch last turns
turns = session.get_last_k_turns(k=5)
for t in turns:
    print("Turn:", t)

# Semantic search
records = session.search_long_term_memories(
    query="summarize the support issue",
    namespace_prefix="/",
    top_k=3
)

for r in records:
    print("Memory:", r)

