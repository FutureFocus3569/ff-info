
import os
import openai
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.views import View
from django.utils.decorators import method_decorator
import json
from .models import CompanyKnowledge
from PyPDF2 import PdfReader
import docx

openai.api_key = os.getenv("OPENAI_API_KEY")

@method_decorator(csrf_exempt, name='dispatch')
class AIChatView(View):
    def post(self, request):
        import traceback
        try:
            data = json.loads(request.body)
            user_message = data.get("message", "")
            if not user_message:
                return JsonResponse({"error": "No message provided."}, status=400)

            # Gather all company knowledge (text and extracted file text)
            knowledge_texts = []
            for entry in CompanyKnowledge.objects.all():
                if entry.content:
                    knowledge_texts.append(entry.content)
                if entry.file:
                    file_path = entry.file.path
                    if file_path.lower().endswith('.pdf'):
                        try:
                            reader = PdfReader(file_path)
                            pdf_text = " ".join(page.extract_text() or '' for page in reader.pages)
                            knowledge_texts.append(pdf_text)
                        except Exception as e:
                            print(f"[AIChatView] PDF extraction error: {e}")
                    elif file_path.lower().endswith(('.docx', '.doc')):
                        try:
                            doc = docx.Document(file_path)
                            doc_text = " ".join([p.text for p in doc.paragraphs])
                            knowledge_texts.append(doc_text)
                        except Exception as e:
                            print(f"[AIChatView] Word extraction error: {e}")

            # Combine all knowledge into a single context string (truncate if too long)
            context = "\n\n".join(knowledge_texts)
            if len(context) > 4000:
                context = context[:4000]  # Truncate to avoid token limits

            prompt = f"You are an AI assistant for our company. Use the following company knowledge to answer the user's question as best as possible.\n\nCompany Knowledge:\n{context}\n\nUser: {user_message}"

            response = openai.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}]
            )
            ai_message = response.choices[0].message.content.strip()
            return JsonResponse({"response": ai_message})
        except Exception as e:
            print("[AIChatView ERROR]", str(e))
            traceback.print_exc()
            return JsonResponse({"error": str(e)}, status=500)
