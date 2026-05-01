from app.services.message_generator import MessageGenerator

def test_message_max_len():
    msg = MessageGenerator().generate({'business_name':'Empresa XPTO'}, 'consultiva')
    assert len(msg) <= 700
