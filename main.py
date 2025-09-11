import os
import json
import textwrap
import streamlit as st

try:
	from groq import Groq
except Exception:
	Groq = None

st.set_page_config(page_title="AI Portfolio + Chatbot", page_icon="🤖", layout="wide")

# ---- Sidebar: Theme & Socials ----
with st.sidebar:
	st.title("🤖 AI Portfolio")
	st.caption("Built with Streamlit + Groq")
	st.divider()
	st.subheader("Socials")
	st.markdown("- [LinkedIn](https://www.linkedin.com/in/johndoe)")
	st.markdown("- [GitHub](https://github.com/johndoe)")
	st.markdown("- [Twitter](https://x.com/johndoe)")
	st.divider()
	st.subheader("Contact")
	st.write("Email: john.doe.ai@example.com")
	st.write("Location: Remote / San Francisco, CA")
	st.write("Open to: AI/ML Engineer, LLM Engineer, MLE")
	st.divider()
	model_name = st.selectbox(
		"Model",
		["llama-3.1-8b-instant", "llama-3.1-70b-versatile", "mixtral-8x7b-32768"],
		index=0,
		help="Groq models; smaller is faster"
	)

# ---- Header ----
st.title("John Doe — AI Engineer")
st.write("I design, build, and deploy AI systems: LLM apps, RAG, agents, and MLOps.")

# ---- Tabs ----
tab_about, tab_skills, tab_projects, tab_experience, tab_chat = st.tabs([
	"About", "Skills", "Projects", "Experience", "Chatbot"
])

def get_portfolio_knowledge() -> str:
	about = textwrap.dedent(
		"""
		Name: John Doe
		Title: AI/LLM Engineer
		Summary: 5+ years building ML and LLM systems (RAG, agents, evals, MLOps).
		Socials: linkedin.com/in/johndoe, github.com/johndoe, x.com/johndoe
		Contact: john.doe.ai@example.com | Remote / SF | Roles: AI/ML Engineer
		"""
	)
	skills = textwrap.dedent(
		"""
		Skills:
		- Languages: Python, TypeScript, SQL
		- Frameworks: LangChain, LlamaIndex, FastAPI, Streamlit
		- Cloud/Infra: AWS, GCP, Docker, Kubernetes
		- Data/ML: PyTorch, scikit-learn, HuggingFace, Weaviate, FAISS
		- Specialties: RAG, Agents, Tool Use, Evaluations, MLOps, Observability
		"""
	)
	projects = textwrap.dedent(
		"""
		Projects:
		1) Personal AI Research Assistant: RAG over 10k notes; hybrid search + reranking; eval harness.
		2) Customer Support LLM Agent: Multi-tool CRM agent; reduced resolution time by 42%.
		3) Code Review Copilot: Static+semantic analysis; CI gate; auto-fixes via PR comments.
		"""
	)
	experience = textwrap.dedent(
		"""
		Experience:
		- Senior LLM Engineer — AcmeAI (2023—Present): Led RAG platform; eval pipeline; +18% accuracy.
		- Machine Learning Engineer — Nova Systems (2020—2023): Ranking models; feature store; K8s deploys.
		- Research Engineer — LabX (2018—2020): Transformer QA prototypes; 2 publications.
		"""
	)
	return f"\n\n".join([about.strip(), skills.strip(), projects.strip(), experience.strip()])

with tab_about:
	st.header("About")
	st.write(
		"""
		I'm an AI Engineer with 5+ years experience building production-grade ML and LLM systems. 
		I specialize in retrieval-augmented generation (RAG), multi-agent workflows, and evaluation.
		Previously shipped AI features to millions of users across consumer and enterprise products.
		"""
	)
	cols = st.columns(3)
	with cols[0]:
		st.metric("Years in AI", 5)
	with cols[1]:
		st.metric("LLM Apps Shipped", 14)
	with cols[2]:
		st.metric("Models Deployed", 30)

with tab_skills:
	st.header("Skills")
	st.write("Languages: Python, TypeScript, SQL")
	st.write("Frameworks: LangChain, LlamaIndex, FastAPI, Streamlit")
	st.write("Cloud/Infra: AWS, GCP, Docker, Kubernetes")
	st.write("Data/ML: PyTorch, scikit-learn, HuggingFace, Weaviate, FAISS")
	st.write("Specialties: RAG, Agents, Tool Use, Evaluations, MLOps, Observability")

with tab_projects:
	st.header("Selected AI Projects")
	st.subheader("1) Personal AI Research Assistant")
	st.write("RAG-based assistant indexing 10k+ notes; hybrid search + reranking; eval harness.")
	st.subheader("2) Customer Support LLM Agent")
	st.write("Multi-tool agent integrated with CRM; reduced resolution time by 42%.")
	st.subheader("3) Code Review Copilot")
	st.write("Static+semantic analysis with LLM suggestions; CI gate with auto-fixes.")

with tab_experience:
	st.header("Experience")
	st.subheader("Senior LLM Engineer — AcmeAI")
	st.caption("2023 — Present")
	st.write("Led RAG platform; built evaluation pipeline; improved answer accuracy by 18%.")
	st.subheader("Machine Learning Engineer — Nova Systems")
	st.caption("2020 — 2023")
	st.write("Trained ranking models; productionized feature store; deployed on Kubernetes.")
	st.subheader("Research Engineer — LabX")
	st.caption("2018 — 2020")
	st.write("Prototyped transformers for domain-specific QA; published 2 conference papers.")

with tab_chat:
	st.header("Ask me anything")
	st.caption("This chatbot knows about my skills, projects, and experience.")

	if "messages" not in st.session_state:
		st.session_state.messages = []
	if "system_initialized" not in st.session_state:
		portfolio_blob = get_portfolio_knowledge()
		system_prompt = textwrap.dedent(
			f"""
			You are a helpful assistant that answers questions about John Doe's portfolio.
			Only answer using the provided portfolio data. If something is unknown, say so.
			Be concise and friendly. Include concrete details when relevant.

			Portfolio Data:
			{portfolio_blob}
			"""
		)
		st.session_state.messages.insert(0, {"role": "system", "content": system_prompt})
		st.session_state.system_initialized = True

	# Render previous messages (excluding system)
	for msg in st.session_state.messages:
		if msg["role"] == "system":
			continue
		with st.chat_message(msg["role"]):
			st.markdown(msg["content"])

	user_input = st.chat_input("Ask about my background, projects, or skills…")
	if user_input:
		st.session_state.messages.append({"role": "user", "content": user_input})
		with st.chat_message("user"):
			st.markdown(user_input)

		assistant_text = None
		api_key = ""
		if not api_key or Groq is None:
			assistant_text = (
				"Set GROQ_API_KEY in your environment and install 'groq' to enable answers."
			)
		else:
			try:
				client = Groq(api_key=api_key)
				completion = client.chat.completions.create(
					model=model_name,
					messages=st.session_state.messages,
					temperature=0.2,
					max_tokens=512,
				)
				assistant_text = completion.choices[0].message.content.strip()
			except Exception as e:
				assistant_text = f"There was an error calling Groq: {e}"

		with st.chat_message("assistant"):
			st.markdown(assistant_text or "(No response)")
		st.session_state.messages.append({"role": "assistant", "content": assistant_text or ""})
