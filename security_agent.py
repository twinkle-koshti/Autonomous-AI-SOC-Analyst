import streamlit as st
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Secure API Key Token Acquisition (Push Protection Compliant)
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY", "YOUR_GROQ_API_KEY_HERE")

# Initialize Shared Enterprise Core Model Engine
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.1)
output_parser = StrOutputParser()

# --- AGENT 1 LAYER: Threat Assessment Analyst ---
threat_prompt = ChatPromptTemplate.from_messages([
    ("system", 
     "Tum ek Senior SOC (Security Operations Center) Threat Intel Analyst ho. "
     "Neeche diye gaye input log stream ya payload code segment ko check karo. "
     "Identify karo ki isme koi Cyber Attack (SQLi, XSS, Path Traversal) hai ya nahi. "
     "Ek structured assessment report Markdown table mein generate karo explaining the Risk Level and Attack Vector."),
    ("human", "{log_payload}")
])
threat_analyst_chain = threat_prompt | llm | output_parser

# --- AGENT 2 LAYER: Vulnerability Remediation Coder ---
remediation_prompt = ChatPromptTemplate.from_messages([
    ("system", 
     "Tum ek expert Secure Code Software Architect ho. Threat Analyst ki analysis report ke aadhar par, "
     "us vulnerability ko permanently close karne ke liye ek optimized, sanitized, aur secure Python patch script generate karo. "
     "Provide ONLY the clean secure executable code containing inline documentation comments without chat dialogue."),
    ("human", "{threat_report}")
])
remediation_chain = remediation_prompt | llm | output_parser

# Streamlit Layout Configuration
st.set_page_config(page_title="AI SOC Security Agent", layout="centered")
st.title("🛡️ Autonomous AI Security Analyst & Patch Engine")
st.write("Analyze raw security incidents, assess infrastructure threat profiles, and compile automated software patches.")

# Input Area for Mock Security Logs or Vulnerable Code Blocks
sample_incident = (
    "SELECT * FROM users WHERE username = 'admin' AND password = '' OR '1'='1';\n"
    "DROP TABLE logs; --"
)
user_incident_input = st.text_area(
    "Paste Unverified Traversed Payload / Malicious Code Segments Here:",
    value=sample_incident,
    height=120
)

if st.button("Initialize Threat Analysis Sequence"):
    if user_incident_input:
        st.write("---")
        
        with st.status("Deploying Virtual AI Security Operations Agents...", expanded=True) as status:
            
            # Step 1: Run Threat Analysis
            st.write("🔍 **[Agent 1 Active: Threat Intelligence Analyst]** Intercepting log blocks for vulnerability signatures...")
            threat_assessment = threat_analyst_chain.invoke({"log_payload": user_incident_input})
            
            with st.expander("📊 View Threat Analysis Report Summary"):
                st.markdown(threat_assessment)
            
            # Step 2: Generate Secure Patch Code
            st.write("🔨 **[Agent 2 Active: Secure Patch Engineer]** Compiling secure sanitized structural code block patches...")
            secure_code_patch = remediation_chain.invoke({"threat_report": threat_assessment})
            
            status.update(label="Cybersecurity Threat Mitigation Sequence Completed!", state="complete", expanded=False)
            
        st.write("---")
        st.subheader("🎯 Defensive Remediation Patch Code")
        st.code(secure_code_patch, language="python")
        
    else:
        st.error("Input traffic logs buffer string area cannot be empty.")
