# Import StreamController modules
# Import python modules
import os

# Import GTK modules
import gi
from src.backend.PluginManager.ActionBase import ActionBase

# Import local libraries
from ...lib.tcp_client import send_command

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk


class ExecuteCommand(ActionBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def on_ready(self):

        icon_path = os.path.join(self.plugin_base.PATH, "assets", "execute.png")

        self.set_media(media_path=icon_path, size=0.75)

    def on_key_down(self):

        settings = self.get_settings()

        target = settings.get("target", "").strip()

        if not target:
            target = "@focus"

        command = settings.get("command", "").strip()

        if not command:
            self.show_error()
            return

        full_command = f"{target}|{command}"

        success = send_command(full_command)

        if not success:
            self.show_error()

    def get_config_rows(self) -> list:

        rows = []

        #
        # Target Row
        #

        self.target_entry = Adw.EntryRow()

        self.target_entry.set_title("Character")

        rows.append(self.target_entry)

        #
        # Target Help Text
        #

        target_help = Gtk.Label(label="Examples: @focus, @main, @all, Charname")

        target_help.set_halign(Gtk.Align.START)

        target_help.add_css_class("dim-label")

        target_help.set_margin_start(12)
        target_help.set_margin_bottom(12)

        rows.append(target_help)

        #
        # Command Row
        #

        self.command_entry = Adw.EntryRow()

        self.command_entry.set_title("Command")

        rows.append(self.command_entry)

        #
        # Command Help Text
        #

        command_help = Gtk.Label(label='Example: input /ma "Cure IV" <t>')

        command_help.set_halign(Gtk.Align.START)

        command_help.add_css_class("dim-label")

        command_help.set_margin_start(12)

        rows.append(command_help)

        #
        # Load settings AFTER widgets exist
        #

        self.load_config_values()

        #
        # Connect signals AFTER loading values
        #

        self.target_entry.connect("changed", self.on_target_changed)

        self.command_entry.connect("changed", self.on_command_changed)

        return rows

    def load_config_values(self):

        settings = self.get_settings()

        self.target_entry.set_text(settings.get("target", ""))

        self.command_entry.set_text(settings.get("command", ""))

    def on_target_changed(self, entry):

        settings = self.get_settings()

        settings["target"] = entry.get_text().strip()

        self.set_settings(settings)

    def on_command_changed(self, entry):

        settings = self.get_settings()

        settings["command"] = entry.get_text().strip()

        self.set_settings(settings)
