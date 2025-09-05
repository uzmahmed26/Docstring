"""
Assignment: Email Agent with Attachments, CC, and BCC
------------------------------------------------------
Ye project ek simple Email Agent banata hai jo email send karne ka 
simulation karta hai including attachments, CC, aur BCC fields.
"""

# ---------------- IMPORTS ----------------
from agents import Agent, ModelSettings, Runner, function_tool
import asyncio
import rich
from connection import config
import os



# ---------------- EMAIL FUNCTION TOOL ----------------
@function_tool(name_override="Send_Email", 
               description_override="Send an email with optional CC, BCC, and attachments.")
def send_email(
    from_email: str, 
    to_email: str, 
    subject: str, 
    body: str, 
    cc: str = None, 
    bcc: str = None, 
    attachment: str = None
) -> str:
    """
    send_email Function
    -------------------
    Simulates sending an email with CC, BCC, and attachment.

    Args:
        from_email (str): Sender's email address.
        to_email (str): Recipient's email address.
        subject (str): Email subject.
        body (str): Email body.
        cc (str, optional): Carbon copy recipient(s).
        bcc (str, optional): Blind carbon copy recipient(s).
        attachment (str, optional): File attachment name.

    Returns:
        str: Confirmation message after sending email.
    """
    output = (
        f"📧 Email Sent!\n"
        f"From: {from_email}\n"
        f"To: {to_email}\n"
    )
    if cc:
        output += f"CC: {cc}\n"
    if bcc:
        output += f"BCC: {bcc}\n"
    output += (
        f"Subject: {subject}\n"
        f"Body: {body}\n"
    )
    if attachment:
        output += f"Attachment: {attachment}\n"
    return output


# ---------------- AGENT CONFIGURATION ----------------
"""
Email Agent
-----------
Ye agent specially email tasks handle karta hai including CC, BCC, aur attachments.
"""
email_agent = Agent(
    name="Email Agent",
    instructions="You are an assistant that helps in sending emails with CC, BCC, and attachments.",
    tools=[send_email],
    model_settings=ModelSettings(
        temperature=0.5,   # Response randomness
        tool_choice="auto"   # Auto tool call
    )
)


# ---------------- MAIN FUNCTION ----------------
async def main():
    """
    Main Function
    -------------
    Runs the agent and prints the final output on terminal.
    """
    result = await Runner.run(
        email_agent,
        "Send an email from uzma_26@gmail.com to ahmed_01@gmail.com with subject 'Assignment', "
        "body 'This is my project email with extra fields.', "
        "cc 'teacher@gmail.com', bcc 'admin@gmail.com', and attachment 'report.pdf'.",
        run_config= config
    )
    rich.print(result.final_output)


# ---------------- ENTRY POINT ----------------

if __name__ == "__main__":
    asyncio.run(main()) 