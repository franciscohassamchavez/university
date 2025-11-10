# -*- coding: utf-8 -*-

# This sample demonstrates handling intents from an Alexa skill using the Alexa Skills Kit SDK for Python.
# Please visit https://alexa.design/cookbook for additional examples on implementing slots, dialog management,
# session persistence, api calls, and more.
# This sample is built using the handler classes approach in skill builder.
import logging
import requests
import ask_sdk_core.utils as ask_utils
from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_core.dispatch_components import AbstractRequestHandler
from ask_sdk_core.dispatch_components import AbstractExceptionHandler
from ask_sdk_core.handler_input import HandlerInput


from ask_sdk_model import Response

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


ESP32_IP = "https://ee77-200-68-167-44.ngrok-free.app/"




class LaunchRequestHandler(AbstractRequestHandler):
    """Handler for Skill Launch."""
    def can_handle(self, handler_input):
        # type: (HandlerInput) -> bool

        return ask_utils.is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input):
        # type: (HandlerInput) -> Response
        speak_output = "Hola, bienvenido a la skill de apoyo para personas en el espectro autista"

        return (
            handler_input.response_builder
                .speak(speak_output)
                .ask(speak_output)
                .response
        )

class EncenderLedHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("EncenderLed")(handler_input)

    def handle(self, handler_input):
        #Enviar solicitud HTTP al ESP32 para encender el LED
        try:
            response = requests.get(f"{ESP32_IP}/on")
            if response.status_code == 200:
                speech_text = "El LED ha sido encendido."
            else:
                speech_text = "Hubo un problema al encender el LED."
        except requests.exceptions.RequestException as e:
            speech_text = f"Ocurrió un error: {e}"

        return handler_input.response_builder.speak(speech_text).ask(speech_text).response


class ApagarLedHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("ApagarLed")(handler_input)

    def handle(self, handler_input):
        #Enviar solicitud HTTP al ESP32 para apagar el LED
        try:
            response = requests.get(f"{ESP32_IP}/off")
            if response.status_code == 200:
                speech_text = "El LED ha sido apagado."
            else:
                speech_text = "Hubo un problema al apagar el LED."
        except requests.exceptions.RequestException as e:
            speech_text = f"Ocurrió un error: {e}"

        return handler_input.response_builder.speak(speech_text).ask(speech_text).response

class SubirBrilloHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("SubirBrillo")(handler_input)

    def handle(self, handler_input):
        try:
            response = requests.get(f"{ESP32_IP}/brighter")
            if response.status_code == 200:
                speech_text = "El brillo del LED ha sido aumentado al máximo."
            else:
                speech_text = "Hubo un problema al aumentar el brillo del LED."
        except requests.exceptions.RequestException as e:
            speech_text = f"Ocurrió un error: {e}"

        return handler_input.response_builder.speak(speech_text).ask(speech_text).response


class BajarBrilloHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("BajarBrillo")(handler_input)

    def handle(self, handler_input):
        try:
            response = requests.get(f"{ESP32_IP}/dimmer")
            if response.status_code == 200:
                speech_text = "El brillo del LED ha sido reducido al mínimo."
            else:
                speech_text = "Hubo un problema al reducir el brillo del LED."
        except requests.exceptions.RequestException as e:
            speech_text = f"Ocurrió un error: {e}"

        return handler_input.response_builder.speak(speech_text).ask(speech_text).response

class RutinaDiariaHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("RutinaDiaria")(handler_input)
    
    def handle(self, handler_input):
        speech_text = "Tu rutina para hoy incluye levantarte a las 8 de la mañana, desayunar a las 8:30 y asistir a terapia a las 10."
        return handler_input.response_builder.speak(speech_text).ask(speech_text).response



class AbrumadoHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("Abrumado")(handler_input)

    def handle(self, handler_input):
        #Usamos SSML para las pausas y las instrucciones
        speech_text = """
        <speak>
            Vamos a comenzar la meditación. Por favor, cierra tus ojos. <break time="3s"/>
            Respira profundamente por la nariz. <break time="3s"/>
            Siente cómo el aire entra en tus pulmones. <break time="2s"/>
            Ahora exhala lentamente por la boca. <break time="3s"/>
            Relájate y escucha este momento de tranquilidad. <break time="5s"/>
            Sigue respirando profundamente mientras te concentras en tu bienestar. <break time="5s"/>
            La meditación ha terminado. Abre los ojos cuando te sientas listo.
        </speak>
        """
        #Enviamos la respuesta con SSML
        return handler_input.response_builder.speak(speech_text).ask(speech_text).response

class MeditacionEnojoHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("MeditacionEnojo")(handler_input)

    def handle(self, handler_input):

        speech_text = (
            "Bienvenido a esta meditación guiada para aliviar el enojo. "
            "<break time='1s'/> Encuentra un lugar tranquilo donde puedas sentarte o recostarte cómodamente. "
            "<break time='2s'/> Cierra los ojos y respira profundamente. "
            "<break time='2s'/> Inhala por la nariz contando hasta cuatro... "
            "<break time='1s'/> Uno... <break time='1s'/> dos... <break time='1s'/> tres... <break time='1s'/> cuatro. "
            "<break time='2s'/> Y ahora, exhala lentamente por la boca contando hasta seis... "
            "<break time='1s'/> Uno... <break time='1s'/> dos... <break time='1s'/> tres... "
            "<break time='1s'/> cuatro... <break time='1s'/> cinco... <break time='1s'/> seis. "
            "<break time='3s'/> Siente cómo la tensión comienza a desaparecer con cada respiración. "
            "<break time='2s'/> Ahora, visualiza una luz cálida entrando en tu cuerpo. "
            "Esta luz comienza desde tu cabeza y se mueve lentamente hacia tus hombros, eliminando toda la tensión. "
            "<break time='3s'/> Siente cómo esta luz cálida recorre tu pecho y tu abdomen, "
            "llenándote de calma y serenidad. "
            "<break time='3s'/> Continúa respirando profundamente mientras permites que esta luz elimine todo el enojo. "
            "<break time='4s'/> Cuando estés listo, abre lentamente los ojos y vuelve al presente, "
            "más tranquilo y relajado. <break time='2s'/> Gracias por tomarte este momento para ti mismo."
        )
        
        return handler_input.response_builder.speak(speech_text).ask(speech_text).response


class JuegoSonidosHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return ask_utils.is_intent_name("JuegoSonidos")(handler_input)

    def handle(self, handler_input):
        #Obtener el estado del juego
        session_attributes = handler_input.attributes_manager.session_attributes

        #Si no se han dado las instrucciones, proporcionarlas
        if "instructions_given" not in session_attributes:
            session_attributes["instructions_given"] = True
            # Instrucciones iniciales
            speech_text = (
                "Bienvenido al juego de sonidos de animales. "
                "Escucharás un sonido de un animal y deberás adivinar qué animal es. "
                "Si aciertas, pasaremos al siguiente sonido, pero si te equivocas, deberás intentarlo de nuevo. "
                "Vamos a comenzar. "
            )
            #Inicializamos el juego después de las instrucciones
            if "animals" not in session_attributes:
                session_attributes['animals'] = [
                    {"name": "perro", "sound_url": "soundbank://soundlibrary/animals/amzn_sfx_dog_small_bark_2x_01"},
                    {"name": "elefante", "sound_url": "soundbank://soundlibrary/animals/amzn_sfx_elephant_02"},
                    {"name": "gato", "sound_url": "soundbank://soundlibrary/animals/amzn_sfx_cat_meow_1x_01"},
                    {"name": "mono", "sound_url": "soundbank://soundlibrary/animals/amzn_sfx_monkey_chimp_01"},
                    {"name": "caballo", "sound_url": "soundbank://soundlibrary/animals/amzn_sfx_horse_gallop_4x_01"}
                ]
                session_attributes['current_animal_index'] = 0  #Empezar con el primer animal
            
            #Reproducir el sonido del primer animal después de las instrucciones
            current_index = session_attributes['current_animal_index']
            animals = session_attributes['animals']
            current_animal = animals[current_index]
            speech_text += f"<audio src='{current_animal['sound_url']}'/> ¿Qué animal es este?"
            return handler_input.response_builder.speak(speech_text).ask("¿Qué animal es este?").response

        #Si las instrucciones ya se dieron, continuar con el flujo normal del juego
        current_index = session_attributes['current_animal_index']
        animals = session_attributes['animals']
        current_animal = animals[current_index]

        #Revisar si hay respuesta del usuario
        intent_request = handler_input.request_envelope.request
        if intent_request.intent.slots and "animal" in intent_request.intent.slots:
            slots = intent_request.intent.slots
            if slots["animal"].value:
                respuesta = slots["animal"].value.lower()
                if respuesta == current_animal["name"]:
                    #Respuesta correcta
                    if current_index + 1 < len(animals):
                        session_attributes['current_animal_index'] += 1  #Avanzar al siguiente animal
                        next_animal = animals[current_index + 1]
                        speech_text = (
                            f"¡Correcto! Era un {current_animal['name']}. "
                            f"Aquí viene el siguiente sonido. "
                            f"<audio src='{next_animal['sound_url']}'/> ¿Qué animal es este?"
                        )
                    else:
                        #Fin del juego
                        speech_text = (
                            f"¡Correcto! Era un {current_animal['name']}. "
                            f"Has identificado todos los animales. ¡Felicidades! "
                            "Si quieres jugar otra vez, solo dilo."
                        )
                        # Reiniciar las variables para permitir otro juego
                        session_attributes["current_animal_index"] = 0
                        return handler_input.response_builder.speak(speech_text).ask(speech_text).response
                else:
                    #Respuesta incorrecta
                    speech_text = (
                        f"No es correcto. Escucha nuevamente. "
                        f"<audio src='{current_animal['sound_url']}'/> ¿Qué animal es este?"
                    )
            else:
                #No se capturó el slot
                speech_text = (
                    f"<audio src='{current_animal['sound_url']}'/> ¿Qué animal es este?"
                )
        else:
            #Si no hay respuesta, repetir el sonido actual
            speech_text = (
                f"<audio src='{current_animal['sound_url']}'/> ¿Qué animal es este?"
            )

        return handler_input.response_builder.speak(speech_text).ask("¿Qué animal es este?").response




class SonidoOlasHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        
        return ask_utils.is_intent_name("SonidoOlas")(handler_input)

    def handle(self, handler_input):
        # Sonido de olas desde la biblioteca de sonidos de Amazon
        enlace_audio = "soundbank://soundlibrary/nature/amzn_sfx_ocean_wave_surf_01"

        #Repetir el audio 3 veces
        audio_repetido = f"<audio src='{enlace_audio}'/><audio src='{enlace_audio}'/><audio src='{enlace_audio}'/>"

        #Respuesta de Alexa
        speech_text = (
            "Reproduciendo sonidos relajantes de olas."
        )

        # Respuesta con el sonido repetido incluido
        return handler_input.response_builder.speak(f"{speech_text} {audio_repetido}").ask(speech_text).response



class HelloWorldIntentHandler(AbstractRequestHandler):
    """Handler for Hello World Intent."""
    def can_handle(self, handler_input):
        # type: (HandlerInput) -> bool
        return ask_utils.is_intent_name("HelloWorldIntent")(handler_input)

    def handle(self, handler_input):
        # type: (HandlerInput) -> Response
        speak_output = "Hello World!"

        return (
            handler_input.response_builder
                .speak(speak_output)
                # .ask("add a reprompt if you want to keep the session open for the user to respond")
                .response
        )


class HelpIntentHandler(AbstractRequestHandler):
    """Handler for Help Intent."""
    def can_handle(self, handler_input):
        # type: (HandlerInput) -> bool
        return ask_utils.is_intent_name("AMAZON.HelpIntent")(handler_input)

    def handle(self, handler_input):
        # type: (HandlerInput) -> Response
        speak_output = "You can say hello to me! How can I help?"

        return (
            handler_input.response_builder
                .speak(speak_output)
                .ask(speak_output)
                .response
        )


class CancelOrStopIntentHandler(AbstractRequestHandler):
    """Single handler for Cancel and Stop Intent."""
    def can_handle(self, handler_input):
        # type: (HandlerInput) -> bool
        return (ask_utils.is_intent_name("AMAZON.CancelIntent")(handler_input) or
                ask_utils.is_intent_name("AMAZON.StopIntent")(handler_input))

    def handle(self, handler_input):
        # type: (HandlerInput) -> Response
        speak_output = "Goodbye!"

        return (
            handler_input.response_builder
                .speak(speak_output)
                .response
        )

class FallbackIntentHandler(AbstractRequestHandler):
    """Single handler for Fallback Intent."""
    def can_handle(self, handler_input):
        # type: (HandlerInput) -> bool
        return ask_utils.is_intent_name("AMAZON.FallbackIntent")(handler_input)

    def handle(self, handler_input):
        # type: (HandlerInput) -> Response
        logger.info("In FallbackIntentHandler")
        speech = "Hmm, I'm not sure. You can say Hello or Help. What would you like to do?"
        reprompt = "I didn't catch that. What can I help you with?"

        return handler_input.response_builder.speak(speech).ask(reprompt).response

class SessionEndedRequestHandler(AbstractRequestHandler):
    """Handler for Session End."""
    def can_handle(self, handler_input):
        # type: (HandlerInput) -> bool
        return ask_utils.is_request_type("SessionEndedRequest")(handler_input)

    def handle(self, handler_input):
        # type: (HandlerInput) -> Response

        # Any cleanup logic goes here.

        return handler_input.response_builder.response


class IntentReflectorHandler(AbstractRequestHandler):
    """The intent reflector is used for interaction model testing and debugging.
    It will simply repeat the intent the user said. You can create custom handlers
    for your intents by defining them above, then also adding them to the request
    handler chain below.
    """
    def can_handle(self, handler_input):
        # type: (HandlerInput) -> bool
        return ask_utils.is_request_type("IntentRequest")(handler_input)

    def handle(self, handler_input):
        # type: (HandlerInput) -> Response
        intent_name = ask_utils.get_intent_name(handler_input)
        speak_output = "You just triggered " + intent_name + "."

        return (
            handler_input.response_builder
                .speak(speak_output)
                # .ask("add a reprompt if you want to keep the session open for the user to respond")
                .response
        )


class CatchAllExceptionHandler(AbstractExceptionHandler):
    """Generic error handling to capture any syntax or routing errors. If you receive an error
    stating the request handler chain is not found, you have not implemented a handler for
    the intent being invoked or included it in the skill builder below.
    """
    def can_handle(self, handler_input, exception):
        # type: (HandlerInput, Exception) -> bool
        return True

    def handle(self, handler_input, exception):
        # type: (HandlerInput, Exception) -> Response
        logger.error(exception, exc_info=True)

        speak_output = "Sorry, I had trouble doing what you asked. Please try again."

        return (
            handler_input.response_builder
                .speak(speak_output)
                .ask(speak_output)
                .response
        )

# The SkillBuilder object acts as the entry point for your skill, routing all request and response
# payloads to the handlers above. Make sure any new handlers or interceptors you've
# defined are included below. The order matters - they're processed top to bottom.


sb = SkillBuilder()

sb.add_request_handler(LaunchRequestHandler())
sb.add_request_handler(EncenderLedHandler())
sb.add_request_handler(ApagarLedHandler())
sb.add_request_handler(SubirBrilloHandler())
sb.add_request_handler(BajarBrilloHandler())
sb.add_request_handler(RutinaDiariaHandler())
sb.add_request_handler(AbrumadoHandler())
sb.add_request_handler(MeditacionEnojoHandler())
sb.add_request_handler(JuegoSonidosHandler())
sb.add_request_handler(SonidoOlasHandler())
sb.add_request_handler(HelloWorldIntentHandler())
sb.add_request_handler(HelpIntentHandler())
sb.add_request_handler(CancelOrStopIntentHandler())
sb.add_request_handler(FallbackIntentHandler())
sb.add_request_handler(SessionEndedRequestHandler())
sb.add_request_handler(IntentReflectorHandler()) # make sure IntentReflectorHandler is last so it doesn't override your custom intent handlers

sb.add_exception_handler(CatchAllExceptionHandler())

lambda_handler = sb.lambda_handler()