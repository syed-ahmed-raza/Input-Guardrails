from agents import Agent, Runner, input_guardrail, GuardrailFunctionOutput, InputGuardrailTripwireTriggered
from pydantic import BaseModel
from connection import config
import asyncio
import rich


class guardoutput(BaseModel):
    response:str
    isotherschool:bool

schoolguardagent = Agent(
    name="School Guard Agent",
    instructions="You are a strict gate keeper who only allows students from 'ABC School' to enter. If the student is from ABC School, allow them and If the student is from any other school, politely refuse entry",
    output_type=guardoutput
)
@input_guardrail
async def Securty_guadrail(ctx,agent,input):
    result = await Runner.run(
        schoolguardagent,input,run_config=config
    )
    rich.print(result.final_output)
    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.isotherschool
    )

student = Agent(
    name="Student",
    instructions="You are a student trying to enter the school gate",
    output_type=guardoutput,
    input_guardrails=[Securty_guadrail]
)

async def main():
    try: 
        result = await Runner.run(
        student,
        "i am from xyz School",
        run_config=config
    )
    except InputGuardrailTripwireTriggered:
        print("You are not Allowed")

if __name__ == "__main__":
    asyncio.run(main())