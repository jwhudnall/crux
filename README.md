# Crux. Email Simplified.
![9AA75CCD-05CB-40EF-87F4-3A61E01CBDD2_4_5005_c](https://github.com/user-attachments/assets/0d328977-6f62-44db-b567-6513d9d825f6)

Let AI handle your email, so you can focus on what matters most.

## Overview
The average person receives over 300 emails a week. That's a lot of email to read, parse and try to distill the most important asks and workplace changes. That's where Crux shines - it uses AI to extract important insights, asks and upcoming workplace changes so you can focus on work that matters.

Due to auth issues and time constraints, the tool currently works from the command line. Eventually the goal was to provide a UI where users can interact with Crux daily, via voice.

The tool uses Microsoft Graph to parse the users outlook inbox (currently only Outlook is supported), and then sends the subject/body to an azure-hosted LLM model to parse and distill the crux of the content.

![09D3EA8C-FC05-4089-9669-70C9A1D8BB2D_4_5005_c](https://github.com/user-attachments/assets/689ac7bd-2e69-4dda-94b4-be7944e1e55b)


The tool is designed to:
- Connect to an Outlook inbox.
- Fetch and parse emails.
- Send them to an LLM for interpretation.
- Extract actionable insights and identify relevant company events or changes.
- Output structured summaries that can be consumed by users.

## Technologies Used

### 📨 Microsoft Graph API
Used to connect to Microsoft Outlook and retrieve email data via the Graph API.

### 🔐 Azure Identity / Microsoft Authentication
Securely authenticates with Microsoft services using OAuth2 and app credentials.

### Artifical Intelligence
The tool leverages Azure's OpenAI studio, leveraging the `gpt-35-turbo` model.

## TODO:
- Port the CLI interface into a more elegant UI.
- Integrate voice, so email summaries can be delivered audibly. 
