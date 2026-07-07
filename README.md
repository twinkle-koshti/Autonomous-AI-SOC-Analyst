# 🛡️ Autonomous AI SOC Analyst & Patch Engine

A production-grade, compliance-secure **Autonomous Cybersecurity Incident Response System** built using **LangChain Core (LCEL)** and **Streamlit**. This application simulates a multi-agent Security Operations Center (SOC) workflow that intercept malicious raw logs/payloads (like SQLi, XSS), maps out infrastructure vulnerability assessment reports, and programmatically compiles secure software remediation patches.

---

## 🚀 Key Engineering Breakthroughs

- **Multi-Agent Decoupled Triaging**: Built two specialized cybersecurity persona matrices (`Threat Intel Analyst` and `Secure Software Architect`) that pass parsed data arrays sequentially to isolate malicious signatures cleanly.
- **Zero-Hallucination Threat Mapping**: Optimized target system context boundaries to force the AI analyst to respond strictly via structured Markdown tracking tables with precise Risk Level definitions.
- **GitHub Push-Protection Safeguards**: Out-of-the-box structural compliance using secure environment object binding (`os.getenv`). This setup guarantees no active enterprise authorization credentials can be accidentally leaked to public clouds during deployment.
- **Real-Time Asynchronous Monitoring Interface**: Utilizes non-blocking Streamlit `st.status` viewport frames to showcase deep pipeline reasoning steps and agent logs smoothly to operators.

---

## 🛠️ Technical Stack Archetype

- **AI Pipeline Core Framework**: LangChain Expression Language Core (`LCEL Runnable Streams`)
- **LLM Enterprise Processor Node**: Groq Client Processing Infrastructure (`llama-3.3-70b-versatile`)
- **Frontend UI Environment**: Streamlit Components Layout Framework
- **Execution Language Engine**: Python 3.12+

---

## ⚙️ Architectural Workflow Sequence



---

## 💻 Local Installation & Usage Steps

1. **Clone the project repository workspace:**
   ```bash
   git clone https://github.com
   cd Autonomous-AI-SOC-Analyst
   ```

2. **Install exact explicit package structures:**
   ```bash
   pip install streamlit langchain-groq langchain-core
   ```

3. **Configure Secure Cloud Access Token Environment:**
   *   On Windows Command Prompt (CMD):
       ```cmd
       set GROQ_API_KEY=your_actual_groq_api_key_here
       ```
   *   On Linux/Bash Terminal:
       ```bash
       export GROQ_API_KEY="your_actual_groq_api_key_here"
       ```

4. **Execute the local service application:**
   ```bash
   streamlit run security_agent.py
   ```

---

## 💡 Engineering Highlights (Interview Pitch Template)
- Engineered a zero-cost, enterprise-ready **AI SecOps Pipeline** that automates static application security testing (SAST) loops by chaining context boundaries dynamically using LangChain runnables.
- Integrated fail-safe regex cleaning buffers inside the backend compiler logic to ensure that generated secure code fragments execute flawlessly without trailing model conversation chatter.
