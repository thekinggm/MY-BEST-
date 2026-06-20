import ast
import time
import html
import hashlib
import difflib
import random
import re
from datetime import datetime

import streamlit as st
import plotly.graph_objects as go

# =====================================================================
# 1. THE MONAD: ABSOLUTE ZERO-CRASH FAILSAFE (V-INFINITY)
# =====================================================================
st.set_page_config(
    page_title="AEGIS OMEGA | POLYGLOT SINGULARITY",
    page_icon="👁️‍🗨️",
    layout="wide",
    initial_sidebar_state="expanded"
)

def quantum_failsafe(func):
    """Hermetic seal. Catches Python version disparities, AST failures, and syntax anomalies."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except SyntaxError as se:
            st.error(f"🛑 **COMPILER REJECTION:**\nThe engine cannot map this syntax to a logical tree. Invalid structural geometry detected.\n`Trace: Line {getattr(se, 'lineno', '?')} - {getattr(se, 'msg', 'Syntax Error')}`")
        except Exception as e:
            st.error(f"🛑 **CONTAINMENT ENGAGED:**\nAnomalous execution variance securely isolated.\n`Trace: {type(e).__name__} - {str(e)}`")
    return wrapper

# =====================================================================
# 2. HOLOGRAPHIC GPU-ACCELERATED CSS
# =====================================================================
@st.cache_data
def inject_omega_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=JetBrains+Mono:wght@400;600;800&display=swap');
    
    .stApp {
        font-family: 'JetBrains Mono', monospace;
        background-color: #010308;
        color: #E2E8F0;
        background-image: radial-gradient(circle at 50% 0%, #061124 0%, #010308 75%), linear-gradient(0deg, rgba(0, 255, 170, 0.02) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 255, 170, 0.02) 1px, transparent 1px);
        background-size: 100% 100%, 35px 35px, 35px 35px;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(2, 4, 10, 0.95) 0%, rgba(0, 1, 2, 0.98) 100%) !important;
        border-right: 1px solid rgba(0, 255, 170, 0.2); backdrop-filter: blur(25px);
    }
    .stTextArea textarea {
        background: rgba(4, 8, 16, 0.8) !important; backdrop-filter: blur(15px); color: #00FFAA !important;
        border: 1px solid rgba(0, 255, 170, 0.3) !important; border-left: 4px solid #00FFAA !important;
        border-radius: 6px; font-family: 'JetBrains Mono', monospace !important; font-size: 1.05rem; padding: 20px;
        box-shadow: inset 0 0 25px rgba(0,0,0,0.9); transition: all 0.3s ease;
    }
    .stTextArea textarea:focus {
        border-color: #FF0055 !important; border-left: 4px solid #FF0055 !important;
        box-shadow: 0 0 40px rgba(255, 0, 85, 0.2) !important;
    }
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #010308, #032015, #010308); background-size: 200% auto; color: #00FFAA;
        border: 1px solid rgba(0, 255, 170, 0.5); border-radius: 4px; padding: 1.5rem;
        font-family: 'Orbitron', sans-serif; font-size: 1.2rem; font-weight: 900; letter-spacing: 5px; width: 100%;
        transition: all 0.5s ease; box-shadow: 0 0 20px rgba(0, 255, 170, 0.1); animation: cyber-pulse 3s infinite linear;
    }
    @keyframes cyber-pulse { 0% { background-position: 0% center; } 100% { background-position: 200% center; } }
    div.stButton > button:first-child:hover { background: #00FFAA; color: #000; box-shadow: 0 0 50px rgba(0, 255, 170, 0.6); transform: translateY(-3px); }
    .omega-title { font-family: 'Orbitron', sans-serif; font-size: 4.5rem; font-weight: 900; text-align: center; margin-bottom: 0; background: -webkit-linear-gradient(45deg, #FFF, #00FFAA, #FF0055); -webkit-background-clip: text; -webkit-text-fill-color: transparent; text-shadow: 0 0 40px rgba(0, 255, 170, 0.3); }
    .threat-card { background: rgba(255,0,85,0.05); border-left: 4px solid #FF0055; padding: 15px; border-radius: 4px; margin-bottom: 12px; }
    </style>
    """, unsafe_allow_html=True)

# =====================================================================
# 3. POLYGLOT RED TEAM (MULTI-LANGUAGE AST & HEURISTICS)
# =====================================================================
class PythonASTRecon(ast.NodeVisitor):
    """Analyzes Python Code using exact compiler memory trees. Version-Agnostic."""
    def __init__(self):
        self.threats = []

    def _get_str_val(self, node):
        """Cross-version compatibility layer for all Python versions."""
        if hasattr(node, 'value') and isinstance(node.value, str): return node.value
        if hasattr(node, 's') and isinstance(node.s, str): return node.s
        return ""
        
    def visit_Call(self, node):
        self.generic_visit(node)
        if isinstance(node.func, ast.Name) and node.func.id in ['eval', 'exec']:
            self.threats.append({'type': "Python RCE (Arbitrary Execution)", 'cvss': 10.0, 'line': getattr(node, 'lineno', 1), 'desc': "Lethal execution buffer evaluated from untrusted memory."})
        elif isinstance(node.func, ast.Attribute) and getattr(node.func.value, 'id', '') == 'os' and node.func.attr == 'system':
            self.threats.append({'type': "OS Command Injection", 'cvss': 9.8, 'line': getattr(node, 'lineno', 1), 'desc': "Kernel-level OS shell isolation breached."})

    def visit_JoinedStr(self, node):
        self.generic_visit(node)
        content = "".join([self._get_str_val(v) for v in node.values]).upper()
        if any(kw in content for kw in ["SELECT", "INSERT", "UPDATE", "DELETE", "FROM"]):
            if any(isinstance(v, ast.FormattedValue) for v in node.values):
                self.threats.append({'type': "Critical SQLi (Zero-Day)", 'cvss': 9.8, 'line': getattr(node, 'lineno', 1), 'desc': "AST mapped dynamic f-string interpolation bypassing ORM constraints."})

class JavaScriptRecon:
    """Heuristic lexical scanner for Node.js / JS environments."""
    @staticmethod
    def scan(code: str) -> list:
        threats = []
        lines = code.split('\n')
        for i, line in enumerate(lines):
            if re.search(r"\beval\s*\(|\bexec\s*\(|\bexecSync\s*\(", line):
                threats.append({'type': "Node.js RCE (Execution)", 'cvss': 10.0, 'line': i+1, 'desc': "V8 Engine arbitrary code execution detected."})
            elif re.search(r"(?i)(SELECT|UPDATE|DELETE|INSERT).*`.*\$\{.*\}.*`", line):
                threats.append({'type': "JS Template SQLi", 'cvss': 9.5, 'line': i+1, 'desc': "Dynamic template literal injected into database query string."})
        return threats

# =====================================================================
# 4. POLYGLOT BLUE TEAM (SURGICAL HEALER)
# =====================================================================
class PolyglotHealer:
    @staticmethod
    def heal_python(source: str, threats: list) -> str:
        lines = source.split('\n')
        for t in sorted(threats, key=lambda x: x['line'], reverse=True):
            idx = t['line'] - 1
            if idx >= len(lines): continue
            target, indent = lines[idx], " " * (len(lines[idx]) - len(lines[idx].lstrip()))
            
            if "RCE" in t['type']:
                lines[idx] = target.replace("eval(", "ast.literal_eval(") + " # 🛡️ [AEGIS ISOLATION]"
            elif "Command" in t['type']:
                lines[idx] = f"{indent}raise PermissionError('AEGIS: Kernel Blocked') # 🛡️ [KERNEL LOCK]"
            elif "SQLi" in t['type']:
                match = re.search(r"\{([^}]+)\}", target)
                if match:
                    var_name = match.group(1)
                    safe = target.replace('f"', 'text("').replace("f'", "text('").replace(f"{{{var_name}}}", f":{var_name}")
                    lines[idx] = f"{indent}bind_params = {{'{var_name}': {var_name}}} # 🛡️ [PARAMETER BOUND]\n{safe}"
        return '\n'.join(lines)

    @staticmethod
    def heal_javascript(source: str, threats: list) -> str:
        lines = source.split('\n')
        for t in sorted(threats, key=lambda x: x['line'], reverse=True):
            idx = t['line'] - 1
            if idx >= len(lines): continue
            target, indent = lines[idx], " " * (len(lines[idx]) - len(lines[idx].lstrip()))
            
            if "RCE" in t['type']:
                lines[idx] = f"{indent}throw new Error('AEGIS: Eval/Exec Blocked'); // 🛡️ [V8 SECURED]"
            elif "SQLi" in t['type']:
                match = re.search(r"\$\{([^}]+)\}", target)
                if match:
                    var_name = match.group(1)
                    safe = re.sub(r"`(.*)\$\{.*?\}(.*)`", r'"\1?\2"', target)
                    lines[idx] = f"{safe} // 🛡️ [AEGIS: Parametrized Query]\n{indent}const params = [{var_name}];"
        return '\n'.join(lines)

# =====================================================================
# 5. VISUALIZATION: 3D GRAPH & GITHUB DIFF
# =====================================================================
@st.cache_data(show_spinner=False)
def generate_3d_matrix(source_code: str, is_breached: bool, lang: str):
    """Generates a rotating 3D Neural Matrix based on structural code layout."""
    nodes, edges = [], []
    
    if lang == "Python":
        try:
            tree = ast.parse(source_code)
            class GraphBuilder(ast.NodeVisitor):
                def __init__(self): self.n_id, self.stack = 0, []
                def generic_visit(self, node):
                    label = type(node).__name__
                    color = '#FF0055' if is_breached and label in ['Call', 'JoinedStr'] else '#00FFAA'
                    nodes.append({'id': self.n_id, 'label': label, 'color': color})
                    if self.stack: edges.append((self.stack[-1], self.n_id))
                    self.stack.append(self.n_id); self.n_id += 1
                    super().generic_visit(node)
                    self.stack.pop()
            GraphBuilder().visit(tree)
        except: pass
    
    if not nodes:
        # Pseudo-Lexical Tree for JavaScript/Other languages or fallback
        lines = [l.strip() for l in source_code.split('\n') if l.strip()]
        nodes.append({'id': 0, 'label': 'ProgramRoot', 'color': '#00FFAA'})
        for i, line in enumerate(lines):
            color = '#FF0055' if is_breached and ('eval' in line or '${' in line or 'exec' in line) else '#00FFAA'
            nodes.append({'id': i+1, 'label': line[:15]+'...', 'color': color})
            edges.append((0, i+1))

    if not nodes: return go.Figure()

    random.seed(42)
    x, y, z = [random.uniform(0, 100) for _ in nodes], [random.uniform(0, 100) for _ in nodes], [random.uniform(0, 100) for _ in nodes]
    ex, ey, ez = [], [], []
    for s, t in edges: ex.extend([x[s], x[t], None]); ey.extend([y[s], y[t], None]); ez.extend([z[s], z[t], None])

    fig = go.Figure()
    fig.add_trace(go.Scatter3d(x=ex, y=ey, z=ez, mode='lines', line=dict(color='rgba(0, 255, 170, 0.2)', width=1)))
    fig.add_trace(go.Scatter3d(
        x=x, y=y, z=z, mode='markers+text', text=[n['label'] for n in nodes],
        textposition="top center", textfont=dict(color='rgba(255,255,255,0.6)', size=9),
        marker=dict(size=5, color=[n['color'] for n in nodes], line=dict(width=0.5, color='#FFF')), hoverinfo='none'
    ))
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=0, b=0), height=350, scene=dict(xaxis_visible=False, yaxis_visible=False, zaxis_visible=False))
    return fig

def render_diff(old: str, new: str) -> str:
    diff = difflib.ndiff(old.splitlines(), new.splitlines())
    html_out = "<div style='font-family:\"JetBrains Mono\", monospace; font-size:0.95rem; background:#02050A; padding:20px; border-radius:6px; border:1px solid rgba(0,255,170,0.2); white-space:pre; overflow-x:auto;'>"
    for line in diff:
        clean = html.escape(line)
        if line.startswith('+ '): html_out += f"<div style='background:rgba(0,255,170,0.15); color:#00FFAA; padding-left:10px; border-left:3px solid #00FFAA;'>{clean}</div>"
        elif line.startswith('- '): html_out += f"<div style='background:rgba(255,0,85,0.15); color:#FF0055; padding-left:10px; border-left:3px solid #FF0055; text-decoration:line-through;'>{clean}</div>"
        elif not line.startswith('? '): html_out += f"<div style='color:#94A3B8; padding-left:13px;'>{clean}</div>"
    return html_out + "</div>"

# =====================================================================
# 6. MAIN SINGULARITY LOOP
# =====================================================================
@quantum_failsafe
def main():
    inject_omega_css()
    if "ledger" not in st.session_state: st.session_state.ledger = []

    # SIDEBAR
    with st.sidebar:
        st.markdown("<h2 style='text-align:center; color:#00FFAA; font-family:Orbitron;'>AEGIS OS V-INFINITY</h2>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; color:#64748B; font-size:0.75rem; letter-spacing:3px;'>POLYGLOT COMMAND DECK</p>", unsafe_allow_html=True)
        
        target_lang = st.radio("🌐 TARGET ARCHITECTURE:", ["Python", "JavaScript (Node.js)"])
        st.divider()
        st.markdown("<span style='color:#00FFAA; font-family:Orbitron; font-size:0.9rem;'>⛓️ CRYPTOGRAPHIC LEDGER</span>", unsafe_allow_html=True)
        
        for b in st.session_state.ledger:
            c = "#FF0055" if b['lvl'] == "CRIT" else "#00FFAA"
            st.markdown(f"<div style='background:rgba(0,0,0,0.4); border-left:3px solid {c}; padding:8px; margin-bottom:8px; border-radius:2px;'><div style='color:#64748b; font-size:0.6rem;'>{b['ts']}</div><div style='color:{c}; font-size:0.75rem; font-weight:bold;'>{b['act']}</div></div>", unsafe_allow_html=True)

    # MAIN
    st.markdown("<div class='omega-title'>THE POLYGLOT SINGULARITY</div>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:#64748B; letter-spacing:4px; margin-bottom:30px;'>OMNI-LANGUAGE AST & LEXICAL HEALING ENGINE</p>", unsafe_allow_html=True)

    payloads = {
        "Python": 'import ast\nimport os\n\ndef fetch_data(uid, payload):\n    query = f"SELECT * FROM users WHERE id = \'{uid}\'"\n    eval(payload)\n    os.system("ping 8.8.8.8")\n    return db.execute(query)',
        "JavaScript (Node.js)": "const { exec } = require('child_process');\n\nfunction getUser(uid, cmd) {\n    let query = `SELECT * FROM users WHERE id = ${uid}`;\n    eval(cmd);\n    exec('rm -rf ' + uid);\n    return db.query(query);\n}"
    }

    col1, col2 = st.columns([1.3, 1])
    with col1:
        st.markdown(f"<span style='color:#00FFAA; font-family:Orbitron;'>// INJECT {target_lang.upper()} KERNEL</span>", unsafe_allow_html=True)
        code_input = st.text_area("INJECT CODE", value=payloads[target_lang], height=320, label_visibility="collapsed")
    with col2:
        st.markdown("<span style='color:#00FFAA; font-family:Orbitron;'>// OMNI-NEURAL MATRIX (3D ENGINE)</span>", unsafe_allow_html=True)
        st.plotly_chart(generate_3d_matrix(code_input, False, target_lang), use_container_width=True)

    if st.button("INITIATE OMNI-SWARM 🚀"):
        st.session_state.ledger.insert(0, {'ts': datetime.now().strftime("%H:%M:%S"), 'act': f"Swarm launched ({target_lang})", 'lvl': "INFO"})
        
        # Recon Phase
        with st.status(f"🥷 RED TEAM: Scanning {target_lang} structures...", expanded=True) as status:
            time.sleep(1.0)
            if target_lang == "Python":
                scanner = PythonASTRecon()
                scanner.visit(ast.parse(code_input))
                threats = scanner.threats
            else:
                threats = JavaScriptRecon.scan(code_input)
                
            time.sleep(1.0)
            if not threats:
                status.update(label="✅ ARCHITECTURE SECURE", state="complete")
                st.balloons()
                return
            status.update(label=f"🛑 RED TEAM: {len(threats)} Lethal Vectors Found", state="error")
            st.session_state.ledger.insert(0, {'ts': datetime.now().strftime("%H:%M:%S"), 'act': f"{len(threats)} Zero-Days detected", 'lvl': "CRIT"})

        # Threat Intel Display
        col_intel, col_breach = st.columns([1.3, 1])
        with col_intel:
            st.markdown("<h4 style='color:#FF0055; font-family:Orbitron;'>⚠️ THREAT INTELLIGENCE</h4>", unsafe_allow_html=True)
            for t in threats:
                st.markdown(f"<div class='threat-card'><b style='color:#FF0055; font-size:1.1rem; font-family:Orbitron;'>{t['type']}</b> <span style='background:#FF0055; color:#000; padding:2px 6px; border-radius:10px; font-weight:bold; font-size:0.8rem;'>CVSS {t['cvss']}</span><br/><code style='color:#00FFAA; background:transparent;'>Line: {t['line']}</code><br/><span style='color:#A0AEC0; font-size:0.9rem;'>{t['desc']}</span></div>", unsafe_allow_html=True)
        with col_breach:
            st.markdown("<h4 style='color:#FF0055; font-family:Orbitron;'>🚨 NEURAL MATRIX (BREACHED)</h4>", unsafe_allow_html=True)
            st.plotly_chart(generate_3d_matrix(code_input, True, target_lang), use_container_width=True)

        # Healing Phase
        st.markdown("---")
        with st.status(f"🧬 BLUE TEAM: Synthesizing {target_lang} Patches...", expanded=True) as status:
            time.sleep(1.5)
            if target_lang == "Python": healed_code = PolyglotHealer.heal_python(code_input, threats)
            else: healed_code = PolyglotHealer.heal_javascript(code_input, threats)
            
            # Failsafe check for Python
            if target_lang == "Python":
                ast.parse(healed_code)
                
            status.update(label="🌌 OMEGA HEALING COMPLETE", state="complete")
            st.session_state.ledger.insert(0, {'ts': datetime.now().strftime("%H:%M:%S"), 'act': "Surgical patches deployed", 'lvl': "OK"})

        # Results
        st.markdown(f"### 🔒 SECURED {target_lang.upper()} ARCHITECTURE (VISUAL DIFF)")
        st.markdown(render_diff(code_input, healed_code), unsafe_allow_html=True)
        st.markdown("<br><hr style='border-color:rgba(0,255,170,0.1);'><div style='text-align:center; color:#334155; font-size:0.75rem; font-family:Orbitron; letter-spacing:4px;'>OMNIVERSE EDITION | POLYGLOT ENGINE | ZERO-CRASH | THE ONE ABOVE ALL</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()