
from kivy.app import App
from kivy.lang import Builder
from jnius import autoclass
from android.permissions import request_permissions, Permission

KV = """
BoxLayout:
    orientation: "vertical"
    padding: 20
    spacing: 15

    Label:
        text: "APPLICATION SMS DOUBLE SIM"
        font_size: "22sp"

    TextInput:
        id: numero
        hint_text: "Numéro du destinataire"
        multiline: False

    Spinner:
        id: sim
        text: "SIM 1"
        values: ["SIM 1", "SIM 2"]

    TextInput:
        id: message
        hint_text: "Votre message"
        multiline: True

    Button:
        text: "ENVOYER"
        on_release: app.envoyer()
"""

class SMSApp(App):
    def build(self):
        request_permissions([
            Permission.SEND_SMS,
            Permission.READ_PHONE_STATE
        ])
        return Builder.load_string(KV)

    def envoyer(self):
        try:
            SmsManager = autoclass('android.telephony.SmsManager')
            SubscriptionManager = autoclass(
                'android.telephony.SubscriptionManager'
            )
            PythonActivity = autoclass(
                'org.kivy.android.PythonActivity'
            )

            activity = PythonActivity.mActivity
            manager = SubscriptionManager.from_(activity)
            liste = manager.getActiveSubscriptionInfoList()

            choix = 0 if self.root.ids.sim.text == "SIM 1" else 1
            info = liste.get(choix)

            sms = SmsManager.getSmsManagerForSubscriptionId(
                info.getSubscriptionId()
            )

            sms.sendTextMessage(
                self.root.ids.numero.text,
                None,
                self.root.ids.message.text,
                None,
                None
            )

            print("Demande d'envoi transmise")

        except Exception as e:
            print("Erreur :", e)

SMSApp().run()
