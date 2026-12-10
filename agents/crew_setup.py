import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from utils.scraper_tool import search_web, scrape_website

load_dotenv()

def get_new_crew():
    # Switch back to Groq for cloud deployment
    groq_llm = LLM(
        model="groq/openai/gpt-oss-20b",
        api_key=os.getenv("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1"
    )

    researcher = Agent(
        role='Senior IT Markedsspesialist',
        goal='Finne de nyeste trendene og tjenestene til konkurrenter i Norge',
        backstory='Du er en ekspert på å analysere IT-markedet i Norge. Du bruker både søkeverktøy og avansert skraping for å få informasjon.',
        verbose=True,
        allow_delegation=False,
        llm=groq_llm,
        tools=[search_web, scrape_website]
    )

    writer = Agent(
        role='Profesjonell Rapportskriver',
        goal='Skrive en klar og profesjonell rapport på norsk for kunden',
        backstory='Du er en dyktig forretningsforfatter som skriver tydelige rapporter på norsk.',
        verbose=True,
        allow_delegation=False,
        llm=groq_llm
    )

    research_task = Task(
        description='Undersøk de nyeste tjenestene og prisendringene til konkurrenter som Kopperud Nordic, Stella IT, og Smidig IT i Norge. Bruk Advanced Web Scraper på nettsidene deres: https://www.kopperudnordic.no, https://www.stella.no, og https://www.smidigit.no. Skriv resultatene på norsk.',
        expected_output='En detaljert oversikt over konkurrentenes nye tjenester og strategier, skrevet på norsk.',
        agent=researcher
    )

    report_task = Task(
        description='Skriv en profesjonell og handlingsorientert daglig rapport for eieren av Trygg Nett basert på forskningsresultatene. Sørg for at hele rapporten er skrevet på norsk.',
        expected_output='En klar og strukturert forretningsrapport på norsk som fremhever viktige funn og gir anbefalinger.',
        agent=writer,
        context=[research_task]
    )

    competitor_crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, report_task],
        process=Process.sequential,
        verbose=True
    )
    
    return competitor_crew
