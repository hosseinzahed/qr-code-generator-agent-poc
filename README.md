# 🔲 QR Code Generator Agent POC

Generate QR codes using an AI agent powered by Azure AI and OpenAI.

## 📁 Project Structure

```
qr-code-generator-agent-poc/
├── README.md
├── requirements.txt
└── src/
    ├── main.py                  # Entry point for the application
    └── qr_code_generator.py     # QR code generation logic
```

## 🚀 Setup Instructions

### 1. Create an Agent in AI Foundry

1. Navigate to [Azure AI Foundry](https://ai.azure.com)
2. Create a new agent in your AI Foundry project
3. Add **Code Interpreter** as a tool to the agent
4. Note the **Agent ID** - you'll need this in the environment variables

### 2. Create Virtual Environment

```powershell
# Create a new virtual environment
python -m venv .venv

# Activate the virtual environment
.venv\Scripts\Activate.ps1
```

### 3. Set Environment Variables

Create a `.env` file in the project root directory with the following variables:

```env
# Azure AI Project Configuration
AZURE_OPENAI_ENDPOINT="https://your-ai-foundry-resource-name.services.ai.azure.com/api/projects/your-ai-foundry-project"

# Azure OpenAI Key
AZURE_OPENAI_API_KEY="your-azure-openai-key"

# Azure AI Agent ID
AI_FOUNDRY_AGENT_ID="your-agent-id-from-ai-foundry"
```

> **Note**: You'll need either Azure AI Projects credentials or OpenAI API key depending on your configuration. The `AI_FOUNDRY_AGENT_ID` is required and should match the agent you created in Step 1.

### 4. Install Dependencies

```powershell
# Install required packages
pip install -r requirements.txt
```

The following packages will be installed:

- `qrcode[pil]` - QR code generation with image support
- `openai` - OpenAI API client
- `azure-ai-projects` - Azure AI Projects SDK
- `azure-identity` - Azure authentication
- `python-dotenv` - Environment variable management

## ▶️ How to Run

```powershell
# Navigate to the src directory
cd src

# Run the application
python main.py
```

## 📊 Sample Input/Output

````
(.venv) PS C:\git\qr-code-generator-agent-poc\src> py main.py
Created thread, ID: thread_n1BJ6Xriu91QdsdYV7HNo6zV
MessageRole.USER:
        Hi, execute the following python code and return the JSON output.
        Do NOT return any additional text, only the JSON output.

        ```python
        import qrcode
        import base...
        MessageRole.AGENT: [{"data": "https://www.leopharma.com", "base64": "iVBORw0KGgoAAAANSUhEUgAAAUoAAAFKAQAAAABTUiuoAAAB/klEQVR4nO2aQYrjMBBFX40FWSrQB+ij2DeYK9tHyQEarGWDwp+FpMTphiEJONGiaiEc+y0+FFX6KsXEnbH8uZcERx111FFHHd0TtR..."

        [DEBUG] Found 3 QR codes to save
        ✓ Image 1 saved to: qr-code-4353.png (Data: https://www.leopharma.com)
        ✓ Image 2 saved to: qr-code-6833.png (Data: https://www.microsoft.com)
        ✓ Image 3 saved to: qr-code-8210.png (Data: https://www.github.com)
````

## 🔧 Features

- 🤖 AI-powered QR code generation using Azure AI agents
- 🖼️ Automatic image saving with unique filenames
- 📦 Base64 encoding support
- 🎯 Multiple QR code generation in a single run
- 💾 Debug logging for troubleshooting

## 📝 Requirements

- Python 3.8 or higher
- Azure AI Projects account (or OpenAI API key)
- Active internet connection

## 🛠️ Technologies Used

- **Python** - Core programming language
- **Azure AI Projects** - AI agent orchestration
- **OpenAI** - Language model integration
- **qrcode** - QR code generation library
- **Pillow** - Image processing
