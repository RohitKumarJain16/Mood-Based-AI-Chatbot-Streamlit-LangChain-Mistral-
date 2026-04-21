# 🤖 Mood-Based AI Chatbot

A mood-aware AI chatbot built with Streamlit, LangChain, and Mistral AI. The chatbot responds in different moods (Sad, Funny, Angry) to provide unique and engaging conversations.

## ✨ Features

- **Three Mood Modes**: Choose between Sad, Funny, or Angry AI responses
- **Streamlit Web Interface**: Beautiful, interactive UI with dark theme
- **LangChain Integration**: Powered by LangChain for conversational AI
- **Mistral AI Model**: Uses the powerful `mistral-small-2506` model
- **Conversation Memory**: Maintains chat history throughout the session
- **Clear Chat Button**: Reset conversation anytime
- **Professional UI**: Styled chat bubbles and responsive design

## 🛠️ Tech Stack

- **Python 3.8+**
- **Streamlit** - Web UI framework
- **LangChain** - LLM orchestration
- **Mistral AI** - Language model
- **python-dotenv** - Environment variable management

## 📋 Prerequisites

Before you start, you'll need:
- Python 3.8 or higher installed on your system
- A Mistral API key (get it from [Mistral AI Console](https://console.mistral.ai))

## 🚀 Installation & Setup

### Step 1: Clone the Repository
```bash
git clone https://github.com/RohitKumarJain16/Mood-Based-AI-Chatbot-Streamlit-LangChain-Mistral-.git
cd Mood-Based-AI-Chatbot-Streamlit-LangChain-Mistral-
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Get Your Mistral API Key
1. Go to [Mistral AI Console](https://console.mistral.ai)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the API key

### Step 5: Create .env File
Create a file named `.env` in the project root directory and add your API key:
```
MISTRAL_API_KEY=your_mistral_api_key_here
```

**⚠️ Important**: Never share or commit your `.env` file. It contains sensitive credentials.

## 📦 Requirements

Create a `requirements.txt` file with these dependencies:
```
streamlit==1.28.1
langchain==0.1.0
langchain-mistralai==0.0.7
python-dotenv==1.0.0
```

Or install directly:
```bash
pip install streamlit==1.28.1 langchain==0.1.0 langchain-mistralai==0.0.7 python-dotenv==1.0.0
```

## ▶️ Running the Application

### Option 1: Streamlit Web Interface (Recommended)
```bash
streamlit run app.py
```
The app will open automatically in your browser at `http://localhost:8501`

### Option 2: Command-Line Interface
```bash
python chatbot.py
```
Follow the prompts to select your preferred mood (1=Sad, 2=Funny, 3=Angry) and start chatting.

## 🎮 How to Use

### Streamlit Version (app.py)
1. Run `streamlit run app.py`
2. Open the link in your browser
3. Use the sidebar to select a mood:
   - 😢 **Sad**: Gloomy, low-energy responses
   - 😂 **Funny**: Witty, humorous responses
   - 😡 **Angry**: Sarcastic, irritated responses
4. Type your message in the chat input
5. The AI will respond in the selected mood
6. Click "🧹 Clear Chat" to start a new conversation

### CLI Version (chatbot.py)
1. Run `python chatbot.py`
2. Select a mood (1, 2, or 3)
3. Type your messages
4. Type `0` to exit the chatbot

## 🔧 Environment Variables

The following environment variables are required:

| Variable | Description | Example |
|----------|-------------|---------|
| `MISTRAL_API_KEY` | Your Mistral AI API key | `abc123xyz...` |

Create a `.env` file in the project root:
```
MISTRAL_API_KEY=your_actual_api_key_here
```

The application uses `python-dotenv` to load these variables automatically.

## 📁 Project Structure

```
Mood-Based-AI-Chatbot-Streamlit-LangChain-Mistral-/
├── app.py                 # Streamlit web application
├── chatbot.py             # CLI chatbot application
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment file
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## 🎯 How It Works

1. **Mood Selection**: User chooses a mood from the sidebar
2. **System Prompt**: A system prompt is set based on the selected mood
3. **User Input**: User types a message
4. **LLM Processing**: Mistral AI processes the message with the mood context
5. **Response**: AI responds in the selected mood
6. **Memory**: Conversation is stored in session state for context

## 🚨 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'streamlit'"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "Error: MISTRAL_API_KEY not found"
**Solution**: Make sure you have a `.env` file in the project root with your API key:
```
MISTRAL_API_KEY=your_api_key_here
```

### Issue: Connection error to Mistral API
**Solution**: 
- Verify your API key is correct
- Check your internet connection
- Visit [Mistral AI Status](https://status.mistral.ai) to check for outages

### Issue: Port 8501 already in use
**Solution**: Run Streamlit on a different port:
```bash
streamlit run app.py --server.port 8502
```

## 📝 Code Examples

### Using the Streamlit App
```python
# The app automatically:
# 1. Loads environment variables
# 2. Initializes the Mistral model
# 3. Manages conversation history
# 4. Handles mood switching
```

### Using the CLI Version
```bash
python chatbot.py
# Choose AI mode (1: sad, 2: funny, 3: angry)
# Enter your choice (1/2/3): 2
# Type messages and chat
# Type 0 to exit
```

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Streamlit** - Amazing framework for building data apps
- **LangChain** - For powerful LLM orchestration
- **Mistral AI** - For the exceptional language model

## 💬 Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Review the troubleshooting section above

## 🔐 Security Notes

- **Never commit your `.env` file** to version control
- **Keep your API key private** - treat it like a password
- **Rotate your API key regularly** for security
- Use `.gitignore` to prevent accidental commits

## 📊 Model Information

- **Model**: `mistral-small-2506`
- **Temperature**: 0.9 (for creative responses)
- **Provider**: Mistral AI

## 🌟 Tips & Tricks

- Experiment with different moods for varied responses
- Use the clear chat button to start fresh conversations
- The AI remembers conversation context within a session
- Change moods mid-conversation to see different perspectives
- Longer prompts may yield more detailed responses

## 📞 Contact

For questions or feedback, please open an issue on the GitHub repository or contact the maintainer.

---

**Happy Chatting! 🎉**
