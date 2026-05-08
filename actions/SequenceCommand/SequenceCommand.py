# Import StreamController modules
# Import python modules
import os
import threading
import time

# Import GTK modules
import gi
from src.backend.PluginManager.ActionBase import ActionBase

from ...lib.tcp_client import send_command

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk


class SequenceCommand(ActionBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.loading = False
        #
        # Store row references
        #

        self.command_rows = []

    def on_ready(self):

        icon_path = os.path.join(self.plugin_base.PATH, "assets", "execute.png")

        self.set_media(media_path=icon_path, size=0.75)

    def on_key_down(self):

        worker = threading.Thread(target=self.run_sequence, daemon=True)

        worker.start()

    def run_sequence(self):

        settings = self.get_settings()

        commands = settings.get("commands", [])

        delay_ms = settings.get("delay_ms", 500)

        on_error = settings.get("on_error", "stop")

        for step in commands:
            target = step.get("target", "").strip()

            #
            # Default blank target to @focus
            #

            if not target:
                target = "@focus"

            command = step.get("command", "").strip()

            #
            # Skip empty commands
            #

            if not command:
                continue

            #
            # Build transport string
            #

            full_command = f"{target}|{command}"

            #
            # Send command
            #

            success = send_command(full_command)

            #
            # Handle transport failure
            #

            if not success:
                self.show_error()

                if on_error == "stop":
                    return

            #
            # Delay between commands
            #

            time.sleep(delay_ms / 1000)

    def get_custom_config_area(self):

        #
        # Main vertical container
        #

        self.main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)

        self.main_box.set_margin_top(12)
        self.main_box.set_margin_bottom(12)
        self.main_box.set_margin_start(12)
        self.main_box.set_margin_end(12)

        self.command_rows = []

        #
        # Header row
        #

        header_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)

        #
        # Character header
        #

        character_header = Gtk.Label(label="Character")

        character_header.set_xalign(0)

        character_header.set_size_request(170, -1)

        header_row.append(character_header)

        #
        # Command header
        #

        command_header = Gtk.Label(label="Command")

        command_header.set_xalign(0)

        command_header.set_hexpand(True)

        header_row.append(command_header)

        #
        # Remove button spacer
        #

        remove_spacer = Gtk.Box()

        remove_spacer.set_size_request(40, -1)

        header_row.append(remove_spacer)

        #
        # Add header row
        #

        self.main_box.append(header_row)

        #
        # Commands container
        #

        self.commands_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)

        self.main_box.append(self.commands_box)

        #
        # Load saved commands
        #

        self.load_commands()

        #
        # Add command button
        #

        add_button = Gtk.Button(label="+ Add Command")

        add_button.connect("clicked", self.on_add_command_clicked)

        self.main_box.append(add_button)

        #
        # Delay label
        #

        delay_label = Gtk.Label(label="Delay Between Commands (ms)")

        delay_label.set_halign(Gtk.Align.START)

        self.main_box.append(delay_label)

        #
        # Delay spin button
        #

        delay_adjustment = Gtk.Adjustment(
            value=500, lower=0, upper=10000, step_increment=100
        )

        self.delay_spin = Gtk.SpinButton(adjustment=delay_adjustment)

        self.delay_spin.connect("value-changed", self.on_delay_changed)

        self.main_box.append(self.delay_spin)

        #
        # Error mode label
        #

        error_label = Gtk.Label(label="On Error")

        error_label.set_halign(Gtk.Align.START)

        self.main_box.append(error_label)

        #
        # Error mode dropdown
        #

        self.error_dropdown = Gtk.DropDown.new_from_strings(
            ["Stop Sequence", "Continue Sequence"]
        )

        self.error_dropdown.connect("notify::selected", self.on_error_mode_changed)

        self.main_box.append(self.error_dropdown)

        settings = self.get_settings()

        #
        # Load delay
        #

        self.delay_spin.set_value(settings.get("delay_ms", 500))

        #
        # Load error mode
        #

        on_error = settings.get("on_error", "stop")

        if on_error == "continue":
            self.error_dropdown.set_selected(1)
        else:
            self.error_dropdown.set_selected(0)

        return self.main_box

    def on_delay_changed(self, spin):

        settings = self.get_settings()

        settings["delay_ms"] = int(spin.get_value())

        self.set_settings(settings)

    def on_error_mode_changed(self, dropdown, param):

        settings = self.get_settings()

        selected = dropdown.get_selected()

        if selected == 0:
            settings["on_error"] = "stop"
        else:
            settings["on_error"] = "continue"

        self.set_settings(settings)

    def add_command_row(self, target_text="", command_text=""):

        #
        # Horizontal row container
        #

        row_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)

        #
        # Target entry
        #

        target_entry = Gtk.Entry()

        target_entry.set_size_request(160, -1)

        target_entry.set_text(target_text)

        target_entry.set_placeholder_text("@focus")

        target_entry.set_tooltip_text("Examples: @focus, @main, @all, Charname")

        row_box.append(target_entry)

        #
        # Command entry
        #

        command_entry = Gtk.Entry()

        command_entry.set_hexpand(True)

        command_entry.set_text(command_text)

        command_entry.set_placeholder_text("input /echo test")

        command_entry.set_tooltip_text('Example: input /ma "Cure IV" <t>')

        row_box.append(command_entry)

        #
        # Save on changes
        #

        target_entry.connect("changed", self.on_commands_changed)

        command_entry.connect("changed", self.on_commands_changed)

        #
        # Remove button
        #

        remove_button = Gtk.Button(label="X")

        remove_button.connect("clicked", self.on_remove_command_clicked, row_box)

        row_box.append(remove_button)

        #
        # Add row to UI
        #

        self.commands_box.append(row_box)

        #
        # Store references
        #

        self.command_rows.append(
            {
                "row_box": row_box,
                "target_entry": target_entry,
                "command_entry": command_entry,
            }
        )

    def on_add_command_clicked(self, button):

        self.add_command_row()

    def on_remove_command_clicked(self, button, row_box):

        #
        # Remove from UI
        #

        self.commands_box.remove(row_box)

        #
        # Remove from stored rows
        #

        self.command_rows = [
            row for row in self.command_rows if row["row_box"] != row_box
        ]

        #
        # Save updated rows
        #

        self.on_commands_changed(None)

    def on_commands_changed(self, widget):
        if self.loading:
            return

        commands = []

        for row in self.command_rows:
            target = row["target_entry"].get_text().strip()

            command = row["command_entry"].get_text().strip()

            #
            # Skip fully empty rows
            #

            if not target and not command:
                continue

            commands.append(
                {
                    "target": target,
                    "command": command,
                }
            )

        settings = self.get_settings()

        settings["commands"] = commands

        self.set_settings(settings)

    def load_commands(self):

        self.loading = True

        settings = self.get_settings()

        commands = settings.get("commands", [])

        #
        # If no saved commands exist,
        # create one empty row
        #

        if not commands:
            self.add_command_row()

            self.loading = False

            return

        #
        # Rebuild saved rows
        #

        for command_data in commands:
            self.add_command_row(
                target_text=command_data.get("target", ""),
                command_text=command_data.get("command", ""),
            )

        self.loading = False
