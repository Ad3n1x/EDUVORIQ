import argostranslate
import argostranslate.translate as tr
class translate():
    def translate(self,text,second_language):
        try:
            translate_text = tr.translate(text,"en",second_language)
            return{
                "status":True,
                "trans_text" : translate_text
            }
        except Exception as e:
            return{
                "status": False,
                "message": str(e)
            }


