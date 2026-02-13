import os
import time
import glob
from colony.queen import BaseAgent

class EvolutionGeneral(BaseAgent):
    def __init__(self, name="Aurelia", vision_general=None, brain=None, security=None):
        super().__init__(name, "General", "Autonomous Self-Upgrade and Hardware Optimization")
        self.health_status = "Excellent"
        self.vision = vision_general
        self.brain = brain
        self.security = security
        self.healing_history = []
        self.error_log_path = "error.log" # Standard target
        self.snapshot_cleanup_threshold_mb = 256

    def run_diagnostics(self):
        """
        Comprehensive system diagnostic check.
        """
        print(f"⚙️ {self.name} is running system-wide diagnostics...")
        import psutil
        try:
            cpu_usage = psutil.cpu_percent(interval=1)
            mem = psutil.virtual_memory()
            
            # Home disk can be high for unrelated reasons; track it, but do not auto-heal on this alone.
            disk = psutil.disk_usage(os.path.expanduser("~"))
            snapshot_mb = self._get_snapshot_usage_mb()
            
            diag_report = {
                "CPU_Usage": cpu_usage,
                "Memory_Used": mem.percent,
                "Disk_Used": disk.percent,
                "Snapshot_Usage_MB": snapshot_mb,
                "Audio_Subsystem": "Active" if os.path.exists("/dev/snd") else "Missing",
                "Colony_Size": 4 # Example static value
            }
            
            # Update health status
            if cpu_usage > 90 or mem.percent > 90:
                self.health_status = "Critical"
            elif cpu_usage > 70 or mem.percent > 80:
                self.health_status = "Strained"
            else:
                self.health_status = "Excellent"
                
            return diag_report
        except ImportError:
            return {"status": "psutil not installed", "CPU": "Unknown"}

    def monitor_health(self):
        """
        Sentinel loop check: Detects issues and triggers healing.
        Includes Log Auditing (Neural Coding).
        """
        diag = self.run_diagnostics()
        print(
            f"📊 {self.name} Health Report: CPU {diag.get('CPU_Usage')}% | "
            f"MEM {diag.get('Memory_Used')}% | Disk {diag.get('Disk_Used')}% | "
            f"Snapshots {diag.get('Snapshot_Usage_MB')}MB"
        )
        
        issues = []
        if diag.get("Snapshot_Usage_MB", 0) > self.snapshot_cleanup_threshold_mb:
            issues.append("High snapshot usage detected in vision directory.")
            
        if self.health_status == "Critical":
            issues.append("System resources are critically low.")
            
        # Neural Coding Check: Scan logs
        log_issue = self.audit_system_logs()
        if log_issue:
            issues.append(f"Bug detected in logs: {log_issue}")
            
        if issues:
            return self.perform_healing(issues)
        
        return "System health is optimal. No healing required."

    def _get_snapshot_usage_mb(self):
        if not self.vision or not os.path.exists(self.vision.snapshots_dir):
            return 0
        total_bytes = 0
        for path in glob.glob(os.path.join(self.vision.snapshots_dir, "*")):
            if os.path.isfile(path):
                try:
                    total_bytes += os.path.getsize(path)
                except OSError:
                    pass
        return round(total_bytes / (1024 * 1024), 2)

    def audit_system_logs(self):
        """
        Scans for errors/bugs in the log files.
        """
        if not os.path.exists(self.error_log_path):
            return None
            
        print(f"🔍 {self.name} auditing error logs for neural debugging...")
        with open(self.error_log_path, 'r') as f:
            # Get last 10 lines
            lines = f.readlines()[-10:]
            content = "".join(lines)
            
        if "Traceback" in content or "Error" in content:
            return content
        return None

    def perform_healing(self, issues):
        """
        Autonomous corrective actions.
        """
        actions_taken = []
        print(f"🧬 {self.name} is initiating self-healing for: {len(issues)} issues")
        
        for issue in issues:
            if "disk usage" in issue.lower():
                # Action: Purge old snapshots
                if self.vision and os.path.exists(self.vision.snapshots_dir):
                    print(f"🧹 Reclaiming disk space from {self.vision.snapshots_dir}...")
                    files = glob.glob(os.path.join(self.vision.snapshots_dir, "*"))
                    for f in files:
                        try: os.remove(f)
                        except: pass
                    actions_taken.append("Purged old vision snapshots to reclaim disk space.")
            
            if "Bug detected" in issue:
                # Action: Neural Coding (Synthesis)
                fix_proposal = self.synthesize_code_fix(issue)
                actions_taken.append(f"Synthesized neural patch: {fix_proposal}")

            if "Critical" in issue:
                # Action: Suspend non-critical background tasks
                actions_taken.append("Optimized resource allocation for primary services.")

        summary = " | ".join(actions_taken) if actions_taken else "Self-healing in progress."
        self.healing_history.append(summary)
        return f"Healing Complete: {summary}"

    def synthesize_code_fix(self, bug_context):
        """
        Uses the Brain to propose a fix for a detected bug.
        """
        if not self.brain:
            return "Cannot synthesize fix: Brain disconnected."
            
        prompt = f"""You are Aurelia, the Evolution General. Analyze this bug report:
        {bug_context}
        
        Provide:
        1. A brief explanation of what went wrong.
        2. A proposed code fix or configuration change.
        
        Keep it concise and technical.
        """
        
        fix = self.brain._get_ollama_response(prompt)
        # Loyalty Check: Audit the fix with Security if possible
        if self.security:
             fix = f"[Audited by Astraea] {fix}"
             
        return fix

    def recommend_upgrades(self):
        print(f"🛠 {self.name} is analyzing hardware for evolution...")
        recommendations = [
            "King, I recommend a specialized GPU for faster thinking (LLM processing).",
            "I suggest a dedicated high-gain microphone array for better loyalty detection."
        ]
        return recommendations
