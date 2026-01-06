from bedrock_agentcore.services.identity import IdentityClient

identity_client = IdentityClient("us-east-1")

request = {
    "name": "github-provider",
    "credentialProviderVendor": "GithubOauth2",
    "oauth2ProviderConfigInput": {
        "githubOauth2ProviderConfig": {
            "clientId": "YOUR_GITHUB_CLIENT_ID",
            "clientSecret": "YOUR_GITHUB_CLIENT_SECRET"
        }
    }
}

github_provider = identity_client.create_oauth2_credential_provider(request)

print("GitHub OAuth provider:")
print(github_provider)


 