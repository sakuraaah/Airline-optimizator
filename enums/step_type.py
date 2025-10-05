from enum import Enum

class StepType(Enum):
	SWAP_DESTINATIONS = "Swap 2 random destinations"
	ADD_DESTINATION = "Add new random destination"
	REMOVE_DESTINATION = "Remove existing random destination"
	SWITCH_FLIGHT_CLASS = "Select another flight class for random selected flight option"
	SWITCH_AIRLINE = "Select another airline for random selected flight option"
	SWITCH_DEPARTURE = "Select another departure date for random selected flight option"
