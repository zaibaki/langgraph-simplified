# LangGraph Agent Orchestration Framework

A beginner-friendly guide to building AI agents using LangGraph - a powerful framework for orchestrating complex agent workflows.

## What is LangGraph?

LangGraph is a library for building stateful, multi-actor applications with LLMs. It enables you to create sophisticated agent workflows where multiple AI agents can collaborate, make decisions, and maintain state throughout complex conversations and tasks.

## Features

- 🤖 **Multi-Agent Orchestration**: Coordinate multiple AI agents working together
- 🔄 **Stateful Workflows**: Maintain context and state across agent interactions
- 🛠️ **Tool Integration**: Easy integration with external tools and APIs
- 📊 **Observability**: Built-in monitoring and debugging with LangSmith
- 🎯 **Flexible Routing**: Dynamic routing between different agent workflows

## Prerequisites

- Python 3.8 or higher
- Basic understanding of Python and AI/LLM concepts
- OpenAI API key (or other supported LLM provider)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone git@github.com:zaibaki/langgraph-simplified.git
cd langgraph-simplified
```

### 2. Create a Virtual Environment

**For Windows:**
```bash
python -m venv langgraph-env
langgraph-env\Scripts\activate
```

**For macOS/Linux:**
```bash
python3 -m venv langgraph-env
source langgraph-env/bin/activate
```

### 3. Install Dependencies

Install the required packages:

```bash
# Core LangGraph and LangSmith for observability
pip install -U langgraph langsmith

# LangChain with OpenAI support
pip install -U "langchain[openai]"

# Environment variable management
pip install python-dotenv
```

### 4. Environment Configuration

Create a `.env` file in your project root:

```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# LangSmith Configuration (optional, for monitoring)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key_here
LANGCHAIN_PROJECT=your_project_name
```

**Important:** Add `.env` to your `.gitignore` file to keep your API keys secure!


## Running the Application

1. Make sure your virtual environment is activated
2. Ensure your `.env` file is configured with valid API keys
3. Run the main application:

```bash
python run.py
```

## Key Concepts

### Agents
Individual AI entities that can reason, make decisions, and use tools to accomplish specific tasks.

### Workflows
Defined sequences of agent interactions and decision points that orchestrate complex multi-step processes.

### State Management
LangGraph maintains state throughout the workflow, allowing agents to share information and context.

### Tools
External functions and APIs that agents can call to interact with the outside world.

## Common Patterns

- **Sequential Workflow**: Agents work in a predefined order
- **Conditional Routing**: Dynamic routing based on agent outputs
- **Parallel Processing**: Multiple agents working simultaneously
- **Human-in-the-Loop**: Incorporating human feedback in workflows

## Debugging and Monitoring

LangSmith provides excellent observability for your LangGraph applications:

1. Visit [LangSmith](https://smith.langchain.com/)
2. Create an account and get your API key
3. Add the LangSmith configuration to your `.env` file
4. Monitor your agent workflows in real-time

## Troubleshooting

### Common Issues

**Import Errors:**
- Ensure all dependencies are installed in your virtual environment
- Check that you're using the correct Python version

**API Key Errors:**
- Verify your `.env` file is in the project root
- Ensure API keys are valid and have sufficient credits

**Environment Issues:**
- Make sure your virtual environment is activated
- Try reinstalling dependencies if you encounter version conflicts

## Next Steps

1. **Explore Examples**: Check the langgraph tutorials for more complex workflows
2. **Add Custom Tools**: Extend your agents with custom tool integrations
3. **Scale Up**: Learn about advanced patterns and optimizations
4. **Community**: Join the LangGraph community for support and ideas

## Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [LangSmith Documentation](https://docs.smith.langchain.com/)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Happy Building! 🚀**

Need help? Open an issue or check the documentation links above.