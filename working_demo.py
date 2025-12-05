import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import BaseOutputParser
from langchain_core.language_models.llms import LLM
import google.generativeai as genai

load_dotenv()

class SimpleOutputParser(BaseOutputParser):
    """Simple output parser"""
    def parse(self, text: str) -> str:
        return text.strip()

class GoogleLLM:
    """Simple Google Gemini wrapper"""
    
    def __init__(self):
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model = genai.GenerativeModel("gemini-2.5-flash")
    
    def _call(self, prompt: str) -> str:
        """Call the real LLM"""
        response = self.model.generate_content(prompt)
        return response.text

class SimpleChain:
    def __init__(self, template, llm, parser):
        self.template = template
        self.llm = llm
        self.parser = parser
    
    def invoke(self, inputs):
        # Step 1: Format template (LangChain templating)
        prompt = self.template.format(**inputs)
        print(f"🔧 Formatted prompt: {prompt[:100]}...")
        
        # Step 2: Call Real LLM
        print(f"🤖 Calling Google Gemini...")
        response = self.llm._call(prompt)
        
        # Step 3: Parse output
        return self.parser.parse(response)

class IdeaGenerator:
    def __init__(self):
        # 1. Create LangChain PromptTemplate
        self.template = PromptTemplate(
            input_variables=["num_ideas", "topic", "audience"],
            template="Generate {num_ideas} creative blog post ideas about {topic} for {audience} audience. Make them engaging and practical."
        )
        
        # 2. Create Real LLM
        self.llm = GoogleLLM()
        
        # 3. Create Parser
        self.parser = SimpleOutputParser()
        
        # 4. Create LCEL Chain: template | llm | parser
        self.chain = SimpleChain(self.template, self.llm, self.parser)
    
    def generate(self, topic, num_ideas=5, audience="general"):
        return self.chain.invoke({
            "topic": topic,
            "num_ideas": num_ideas,
            "audience": audience
        })

def main():
    
    generator = IdeaGenerator()
    print("✓ LangChain components ready!")
    
    while True:
        topic = input("\nEnter topic: ").strip()
        if not topic:
            break
            
        print(f"\n🔗 LCEL Chain: PromptTemplate | LLM | OutputParser")
        
        try:
            result = generator.generate(topic)
            
            print(f"\n📝 Generated Ideas:")
            print("-" * 40)
            print(result)
            print("-" * 40)
            
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please check your API key or try again.")
        
        if input("\nAnother topic? (y/n): ").lower() != 'y':
            break
    
    print("\n🎉 LangChain workflow completed!")

if __name__ == "__main__":
    main()