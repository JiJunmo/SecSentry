from abc import ABC, abstractmethod
from typing import List, Dict, Any

class LanguagePlugin(ABC):
    """
    Abstract base class for all language-specific analysis plugins.
    Ensures that SecSentry is highly extensible.
    """
    
    @abstractmethod
    def extract_sources(self, diff_content: str) -> List[Dict[str, Any]]:
        """
        Extract newly added external entry points (Sources).
        """
        pass

    @abstractmethod
    def extract_sinks(self, diff_content: str) -> List[Dict[str, Any]]:
        """
        Extract newly added sensitive/risky operations (Sinks).
        """
        pass

    @abstractmethod
    def get_atlas_language_id(self) -> str:
        """
        Return the tree-sitter language identifier used by Atlas.
        """
        pass
