import sqlite3
import json
import os
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional, Tuple

class MemoryManager:
    """
    The Queen's Long-Term Memory System
    Stores conversations, learned knowledge, and preferences persistently.
    """
    
    def __init__(self, memory_dir: str = None):
        """
        Initialize the memory system.
        Creates SQLite databases for conversation and knowledge storage.
        """
        # Set default memory directory
        if memory_dir is None:
            home = Path.home()
            memory_dir = home / ".delila" / "memory"
        else:
            memory_dir = Path(memory_dir)
        
        # Create directory if it doesn't exist
        memory_dir.mkdir(parents=True, exist_ok=True)
        
        self.memory_dir = memory_dir
        self.conv_db_path = memory_dir / "conversations.db"
        self.knowledge_db_path = memory_dir / "knowledge.db"
        
        # Initialize databases
        self._init_conversation_db()
        self._init_knowledge_db()
        
        print(f"🧠 Memory initialized at: {self.memory_dir}")
    
    def _init_conversation_db(self):
        """Create the conversation history database schema."""
        conn = sqlite3.connect(str(self.conv_db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                speaker TEXT NOT NULL,
                message TEXT NOT NULL,
                context TEXT,
                session_id TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_timestamp 
            ON conversations(timestamp DESC)
        ''')
        
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_speaker 
            ON conversations(speaker)
        ''')
        
        conn.commit()
        conn.close()
    
    def _init_knowledge_db(self):
        """Create the knowledge base database schema."""
        conn = sqlite3.connect(str(self.knowledge_db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS knowledge (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                content TEXT NOT NULL,
                source TEXT,
                confidence REAL DEFAULT 1.0,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                key TEXT NOT NULL,
                value TEXT NOT NULL,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(category, key)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def store_conversation(self, speaker: str, message: str, context: Dict = None, session_id: str = None):
        """
        Store a conversation message.
        
        Args:
            speaker: 'King' or 'Queen'
            message: The actual message text
            context: Optional metadata (mood, intent, etc.)
            session_id: Optional session identifier
        """
        conn = sqlite3.connect(str(self.conv_db_path))
        cursor = conn.cursor()
        
        context_json = json.dumps(context) if context else None
        
        cursor.execute('''
            INSERT INTO conversations (speaker, message, context, session_id)
            VALUES (?, ?, ?, ?)
        ''', (speaker, message, context_json, session_id))
        
        conn.commit()
        conn.close()
    
    def recall_recent_conversations(self, limit: int = 10, speaker: str = None) -> List[Tuple]:
        """
        Retrieve recent conversations.
        
        Args:
            limit: Number of messages to retrieve
            speaker: Optional filter by speaker ('King' or 'Queen')
        
        Returns:
            List of (timestamp, speaker, message, context) tuples
        """
        conn = sqlite3.connect(str(self.conv_db_path))
        cursor = conn.cursor()
        
        if speaker:
            cursor.execute('''
                SELECT timestamp, speaker, message, context
                FROM conversations
                WHERE speaker = ?
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (speaker, limit))
        else:
            cursor.execute('''
                SELECT timestamp, speaker, message, context
                FROM conversations
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (limit,))
        
        results = cursor.fetchall()
        conn.close()
        
        return results
    
    def search_conversations(self, query: str, limit: int = 5) -> List[Tuple]:
        """
        Search for conversations containing specific text.
        
        Args:
            query: Search term
            limit: Maximum results to return
        
        Returns:
            List of matching (timestamp, speaker, message) tuples
        """
        conn = sqlite3.connect(str(self.conv_db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT timestamp, speaker, message
            FROM conversations
            WHERE message LIKE ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (f'%{query}%', limit))
        
        results = cursor.fetchall()
        conn.close()
        
        return results
    
    def learn(self, topic: str, content: str, source: str = "conversation", confidence: float = 1.0):
        """
        Store learned knowledge.
        
        Args:
            topic: Subject category
            content: The actual knowledge
            source: Where this was learned from
            confidence: How confident we are (0.0 to 1.0)
        """
        conn = sqlite3.connect(str(self.knowledge_db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO knowledge (topic, content, source, confidence)
            VALUES (?, ?, ?, ?)
        ''', (topic, content, source, confidence))
        
        conn.commit()
        conn.close()
    
    def recall_knowledge(self, topic: str = None, limit: int = 5) -> List[Tuple]:
        """
        Retrieve stored knowledge.
        
        Args:
            topic: Optional topic filter
            limit: Maximum results
        
        Returns:
            List of (topic, content, source, confidence, timestamp) tuples
        """
        conn = sqlite3.connect(str(self.knowledge_db_path))
        cursor = conn.cursor()
        
        if topic:
            cursor.execute('''
                SELECT topic, content, source, confidence, timestamp
                FROM knowledge
                WHERE topic LIKE ?
                ORDER BY confidence DESC, timestamp DESC
                LIMIT ?
            ''', (f'%{topic}%', limit))
        else:
            cursor.execute('''
                SELECT topic, content, source, confidence, timestamp
                FROM knowledge
                ORDER BY timestamp DESC
                LIMIT ?
            ''', (limit,))
        
        results = cursor.fetchall()
        conn.close()
        
        return results
    
    def set_preference(self, category: str, key: str, value: str):
        """
        Store or update a user preference.
        
        Args:
            category: Preference category (e.g., 'voice', 'behavior')
            key: Preference name
            value: Preference value
        """
        conn = sqlite3.connect(str(self.knowledge_db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO preferences (category, key, value, updated_at)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
        ''', (category, key, value))
        
        conn.commit()
        conn.close()
    
    def get_preference(self, category: str, key: str) -> Optional[str]:
        """
        Retrieve a stored preference.
        
        Args:
            category: Preference category
            key: Preference name
        
        Returns:
            The preference value or None if not found
        """
        conn = sqlite3.connect(str(self.knowledge_db_path))
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT value FROM preferences
            WHERE category = ? AND key = ?
        ''', (category, key))
        
        result = cursor.fetchone()
        conn.close()
        
        return result[0] if result else None
    
    def get_context_summary(self, recent_messages: int = 5) -> str:
        """
        Generate a summary of recent context for the Queen to use.
        
        Args:
            recent_messages: Number of recent messages to include
        
        Returns:
            A formatted string summarizing recent context
        """
        recent = self.recall_recent_conversations(limit=recent_messages)
        
        if not recent:
            return "No previous context available."
        
        summary = "Recent conversation context:\n"
        for timestamp, speaker, message, _ in reversed(recent):
            summary += f"  {speaker}: {message[:100]}...\n" if len(message) > 100 else f"  {speaker}: {message}\n"
        
        return summary
    
    def get_memory_stats(self) -> Dict:
        """
        Get statistics about stored memories.
        
        Returns:
            Dictionary with memory stats
        """
        conn_conv = sqlite3.connect(str(self.conv_db_path))
        conn_know = sqlite3.connect(str(self.knowledge_db_path))
        
        cursor_conv = conn_conv.cursor()
        cursor_know = conn_know.cursor()
        
        # Count conversations
        cursor_conv.execute('SELECT COUNT(*) FROM conversations')
        total_conversations = cursor_conv.fetchone()[0]
        
        cursor_conv.execute('SELECT COUNT(*) FROM conversations WHERE speaker = "King"')
        king_messages = cursor_conv.fetchone()[0]
        
        cursor_conv.execute('SELECT COUNT(*) FROM conversations WHERE speaker = "Queen"')
        queen_messages = cursor_conv.fetchone()[0]
        
        # Count knowledge
        cursor_know.execute('SELECT COUNT(*) FROM knowledge')
        total_knowledge = cursor_know.fetchone()[0]
        
        cursor_know.execute('SELECT COUNT(*) FROM preferences')
        total_preferences = cursor_know.fetchone()[0]
        
        conn_conv.close()
        conn_know.close()
        
        return {
            "total_conversations": total_conversations,
            "king_messages": king_messages,
            "queen_messages": queen_messages,
            "knowledge_entries": total_knowledge,
            "preferences": total_preferences
        }
