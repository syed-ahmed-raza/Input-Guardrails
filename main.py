from agents import Agent, Runner, input_guardrail, GuardrailFunctionOutput, InputGuardrailTripwireTriggered
from pydantic import BaseModel
from connection import config
import asyncio
import rich

class TimingOutput(BaseModel):
    response:str
    ischangerequest:bool


Time_cheacking_agent=Agent(
    name="Time Cheaking Agent",
    instructions="Your job is to respond about class timings. If user wants to view, give them info. If they want to change, give polite denial message",
    output_type=TimingOutput
)    
@input_guardrail
async def Securty_guadrail(ctx,agent,input):
    result = await Runner.run(
        Time_cheacking_agent,input,run_config=config
    )
    rich.print(result.final_output)
    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.ischangerequest
    )

Student = Agent(
    name="Student Agent",
    instructions="You are a student agent You are the main entry point for student queries about timings",
    output_type=TimingOutput,
    input_guardrails=[Securty_guadrail]
)

async def main():
    try: 
        result = await Runner.run(
        Student,
        "i Want To Change My Class timings",
        run_config=config
    )
    except InputGuardrailTripwireTriggered:
        print("Cannot Process This Request")

if __name__ == "__main__":
    asyncio.run(main())

