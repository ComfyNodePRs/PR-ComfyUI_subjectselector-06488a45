import os
import re

class ComfyUI_subjectselector:
    subjects_cache = []

    @classmethod
    def INPUT_TYPES(cls):
        cls.refresh_subjects_list()
        return {
            "required": {
                "subject": (sorted(cls.subjects_cache),),
            },
            "optional": {
                "refresh": (["⟳ Refresh Subjects"],),
            }
        }

    RETURN_TYPES = ("STRING", "STRING",)
    RETURN_NAMES = ("text", "preview",)
    FUNCTION = "load_subject"
    CATEGORY = "Custom/Subject"

    @classmethod
    def refresh_subjects_list(cls):
        subject_dir = os.path.join(os.path.dirname(__file__), "SubjectFiles")
        if not os.path.exists(subject_dir):
            os.makedirs(subject_dir)
        cls.subjects_cache = [f[:-4] for f in os.listdir(subject_dir) if f.endswith(".txt")]

    def load_subject(self, subject, refresh=None):
        subject_dir = os.path.join(os.path.dirname(__file__), "SubjectFiles")
        file_path = os.path.join(subject_dir, f"{subject}.txt")

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read().strip()
        except Exception as e:
            content = f"Error loading subject file: {e}"

        # Output same content twice: once for processing, once for preview
        return (content, content)


# ✅ Required: register the node with ComfyUI
NODE_CLASS_MAPPINGS = {
    "ComfyUI_subjectselector": ComfyUI_subjectselector
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ComfyUI_subjectselector": "Subject Selector"
}
