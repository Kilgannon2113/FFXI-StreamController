# Import StreamController modules
from src.backend.PluginManager.ActionHolder import ActionHolder
from src.backend.PluginManager.PluginBase import PluginBase

# Import actions
from .actions.ExecuteCommand.ExecuteCommand import ExecuteCommand
from .actions.SequenceCommand.SequenceCommand import SequenceCommand


class FFXIStreamController(PluginBase):
    def __init__(self):
        super().__init__()

        self.lm = self.locale_manager

        #
        # Register actions
        #

        self.execute_command_holder = ActionHolder(
            plugin_base=self,
            action_base=ExecuteCommand,
            action_id="com_ffxi_streamcontroller::ExecuteCommand",
            action_name="Execute Command",
        )

        self.add_action_holder(self.execute_command_holder)

        #
        # Sequence Command
        #

        self.sequence_command_holder = ActionHolder(
            plugin_base=self,
            action_base=SequenceCommand,
            action_id="com_ffxi_streamcontroller::SequenceCommand",
            action_name="Sequence Command",
        )

        self.add_action_holder(self.sequence_command_holder)

        #
        # Register plugin
        #

        self.register(
            plugin_name="FFXI StreamController",
            github_repo="https://github.com/Kilgannon2113/FFXI-StreamController.git",
            plugin_version="0.1.0",
            app_version="1.5.0-beta.13",
        )
