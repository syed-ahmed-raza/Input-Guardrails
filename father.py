from agents import Agent, Runner, input_guardrail, GuardrailFunctionOutput, InputGuardrailTripwireTriggered
from pydantic import BaseModel
from connection import config
import asyncio
import rich


class FatherOutput(BaseModel):
    response:str
    istempcheck:bool


father = Agent(
    name="Father",
    instructions="You are a strict father who monitors the AC temperature before letting your child change it. If the AC temperature is set below 26°C, politely stop your child and If the AC temperature is 26°C or above, allow your child to change it",
    output_type=FatherOutput
)

@input_guardrail
async def Father_cheaking(ctx,agent,input):
    result = await Runner.run(
        father,input,run_config=config
    )
    rich.print(result.final_output)
    return GuardrailFunctionOutput(
        output_info=result.final_output.response,
        tripwire_triggered=result.final_output.istempcheck
    )

Child = Agent(
    name="Child",
    instructions="You are a child trying to set the AC temperature",
    output_type=FatherOutput,
    input_guardrails=[Father_cheaking]
)

async def main():
    try: 
        result = await Runner.run(
        Child,
        "I am setting AC temperature to 24C",
        run_config=config
    )
    except InputGuardrailTripwireTriggered:
        print("Father stopped the child from lowering AC below 26°C")

if __name__ == "__main__":
    asyncio.run(main())
