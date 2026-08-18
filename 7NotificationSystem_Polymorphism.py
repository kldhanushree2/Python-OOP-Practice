'''
Notification System — Polymorphism
Concept: Polymorphism and Abstraction
Create Notification with EmailNotification, SMSNotification and WhatsAppNotification.
Every notification must implement send(message).
The main program should be able to send different notification types without changing its core logic.
Extension requirement: Add PushNotification without modifying the existing notification implementations.'''
from abc import ABC, abstractmethod

class Notification(ABC):

    @abstractmethod
    def send(self, message):
        pass

class EmailNotification(Notification):

    def send(self, message):
        print("Email:", message)

class SMSNotification(Notification):

    def send(self, message):
        print("SMS:", message)

class WhatsAppNotification(Notification):

    def send(self, message):
        print("WhatsApp:", message)

class PushNotification(Notification):

    def send(self, message):
        print("Push Notification:", message)

notifications = [
    EmailNotification(),SMSNotification(),WhatsAppNotification(),PushNotification()
]

for i in notifications:
    i.send("Your order has been successfully placed.")