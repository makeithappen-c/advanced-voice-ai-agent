from  livekit.agents import (
    Agent,
    RunContext,
    function_tool,
    llm
)
from prompts import INSTRUCTIONS
import enum
from typing import Annotated
import logging
from db_driver import DatabaseDriver

logger = logging.getLogger("user-data")
logger.setLevel(logging.INFO)

DB = DatabaseDriver()

class CarDetails(enum.Enum):
    VIN = "vin"
    Make = "make"
    Model = "model"
    Year = "year"



class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions=INSTRUCTIONS)
        self._car_details = {
            CarDetails.VIN: "",
            CarDetails.Make: "",
            CarDetails.Model: "",
            CarDetails.Year: ""
        }

    async def get_car_str(self):
        car_str = ""
        for key, value in self._car_details.items():
            car_str += f"{key}: {value}\n"
            
        return car_str
    

    @function_tool()
    async def lookup_car(self, context:RunContext, vin : str) -> str:
        """
        Look up a car by its VIN.

        Args:
            vin: The Vehicle Identification Number to look up.
        """
        logger.info("lookup car - vin: %s", vin)
        
        result = DB.get_car_by_vin(vin)
        if result is None:
            return "Car not found"
        
        self._car_details = {
            CarDetails.VIN: result.vin,
            CarDetails.Make: result.make,
            CarDetails.Model: result.model,
            CarDetails.Year: result.year
        }
        
        return f"The car details are: {await self.get_car_str()}"
    
    @function_tool()
    async def get_car_details(self):
        """
        get the details of the current car

        """
        logger.info("get car  details")
        return f"The car details are: {await self.get_car_str()}"

    @function_tool()
    async def create_car(self, context:RunContext, vin : str,make: str, model:str, year:int) -> str:
        """
        Create a new Car

        Args:
            vin:  The vin of the vehicle.
            make: The make of the vehicle.
            model:  The model of the vehicle.
            year:  The year of the vehicle.
        """

        logger.info("create car - vin: %s, make: %s, model: %s, year: %s", vin, make, model, year)
        result = DB.create_car(vin, make, model, year)
        if result is None:
            return "Failed to create car"
        
        self._car_details = {
            CarDetails.VIN: result.vin,
            CarDetails.Make: result.make,
            CarDetails.Model: result.model,
            CarDetails.Year: result.year
        }
        
        return "car created!"
    
    def has_car(self):
        return self._car_details[CarDetails.VIN] != ""
    
   
    


