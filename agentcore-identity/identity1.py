from bedrock_agentcore.services.identity import IdentityClient

# Initialize client (region must match)
identity_client = IdentityClient("us-east-1")

# Create workload identity
response = identity_client.create_workload_identity(
    name="my-python-agent1"
)

agent_arn = response["workloadIdentityArn"]
print("Created agent identity ARN:", agent_arn)
print("this is Bedrock AgentCore")


 