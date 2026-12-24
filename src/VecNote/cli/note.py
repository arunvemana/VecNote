import subprocess

from pydantic import BaseModel
from pydantic_settings import CliApp, CliSubCommand
from VecNote.note import Note
from VecNote.config import Dir_path, file_name_format, local_model_path, setting
from VecNote.ml_model import generate_context
from pathlib import Path


class NoteCreate(BaseModel):
    """
    Create a new note.
    """

    def cli_cmd(self):
        print("Creating the a new empty note.")
        dire_path = Dir_path
        note = Note.create_empty(dire_path, file_name_format)
        setting.last_file_creation_name = str(note.path)
        setting.save()
        print(f"Note was create successfully.: {note.path.as_posix()}")



class NoteEdit(BaseModel):
    """
    Edit a new note.
    """
    path: Path | None = None


    def cli_cmd(self):
        print("editing the Note")
        path = self.path or setting.last_file_creation_name
        if path is None:
            print("No path was given to create")
            return
        note = Note.from_path(path)
        subprocess.run([setting.editor, note.path.as_posix()])

class NoteContext(BaseModel):
    """
    Generate the context for the note.
    """
    path : Path | None = None
    def cli_cmd(self):
        print("Generating the context for the note")
        path = self.path or setting.last_file_creation_name
        if path is None:
            print("No path was given to generate")
            return
        note = Note.from_path(path)
        note.load()
        model_path = local_model_path/setting.llm_model
        print(model_path)
        # generated_context = generate_context(raw_text="netflix account:-\narunsai4b6@gmail.com\npassword:it'smeButnotme",model_path=model_path)
        generated_context = generate_context(raw_text=note.content,model_path=model_path)
        print(generated_context)

class NoteCommands(BaseModel):
    """
    List of Note commands
    """
    create: CliSubCommand[NoteCreate]
    edit: CliSubCommand[NoteEdit]
    generate: CliSubCommand[NoteContext]

    def cli_cmd(self):
        CliApp.run_subcommand(self)
