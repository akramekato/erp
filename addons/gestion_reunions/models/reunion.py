from odoo import models, fields

class GestionReunion(models.Model):
    _name = 'gestion.reunion'
    _description = 'Gestion des Réunions'

    name = fields.Char(string='Intitulé', required=True, help="Ex: Réunion Projet 2026")
    organisateur = fields.Char(string='Organisateur', help="Ex: MIRBAH Abdelhak")
    date_reunion = fields.Datetime(string='Date et heure')
    salle = fields.Char(string='Lieu')
    participants = fields.Text(string='Participants')
    etat = fields.Selection([
        ('planifiee', 'Planifiée'),
        ('terminee', 'Terminée'),
        ('annulee', 'Annulée')
    ], string='État', default='planifiee')
    compte_rendu = fields.Text(string='Compte rendu', help="Résumé / décisions prises")
