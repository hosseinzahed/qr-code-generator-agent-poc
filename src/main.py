import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.agents.models import ListSortOrder
from dotenv import load_dotenv

load_dotenv(override=True)

project = AIProjectClient(
    credential=DefaultAzureCredential(),
    endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"))
agent = project.agents.get_agent(os.getenv("AI_FOUNDRY_AGENT_ID"))

thread = project.agents.threads.create()
print(f"Created thread, ID: {thread.id}")

# Read the QR code generator script
with open("qr_code_generator.py", "r") as f:
    qr_generator_code = f.read()

# List of URLs to generate QR codes for
urls = [
    "https://www.leopharma.com",
    "https://www.microsoft.com",
    "https://www.github.com"
]

# Replace the placeholder with actual data list
import json
qr_code_content = qr_generator_code.replace(
    'data_list = ["PLACEHOLDER_DATA"]',
    f'data_list = {json.dumps(urls)}'
)

message = project.agents.messages.create(
    thread_id=thread.id,
    role="user",
    content=f"""
        Hi, execute the following python code and return the JSON output.
        Do NOT return any additional text, only the JSON output.
        
        ```python
        {qr_code_content}
        ```    
    """
)

run = project.agents.runs.create_and_process(
    thread_id=thread.id,
    agent_id=agent.id)

if run.status == "failed":
    print(f"Run failed: {run.last_error}")
else:
    messages = project.agents.messages.list(
        thread_id=thread.id, order=ListSortOrder.ASCENDING)

    import base64
    import re
    import random
    import json
    
    for message in messages:
        if message.text_messages:
            text_content = message.text_messages[-1].text.value
            print(f"{message.role}: {text_content[:200]}..." if len(text_content) > 200 else f"{message.role}: {text_content}")
            
            # Extract JSON from agent response and save images locally
            if message.role == "assistant":
                try:
                    # Try to extract JSON from the response
                    # Remove markdown code blocks if present
                    json_str = re.sub(r'```json\s*|```\s*', '', text_content).strip()
                    
                    # Parse JSON
                    results = json.loads(json_str)
                    
                    print(f"\n[DEBUG] Found {len(results)} QR codes to save")
                    
                    # Save each image
                    for idx, result in enumerate(results):
                        base64_str = result['base64']
                        data_url = result['data']
                        
                        img_data = base64.b64decode(base64_str)
                        random_num = random.randint(1000, 9999)
                        output_path = f"qr-code-{random_num}.png"
                        
                        with open(output_path, "wb") as f:
                            f.write(img_data)
                        
                        print(f"✓ Image {idx + 1} saved to: {output_path} (Data: {data_url})")
                    
                except json.JSONDecodeError as e:
                    print(f"✗ Error parsing JSON: {e}")
                except Exception as e:
                    print(f"✗ Error processing images: {e}")
