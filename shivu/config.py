class Config(object):
    LOGGER = True

    # Get this value from my.telegram.org/apps
    OWNER_ID = "8728900684"
    sudo_users = "8728900684", "8349286631"
    GROUP_ID = -5371368931
    TOKEN = "9191013699:AAHLAjJ2u5UwYKKzE7BOU45KgdsETiEMz_4"
    mongo_url = "mongodb+srv://catogameplay_db_user:<toku123>@cluster0.2hyrmza.mongodb.net/"
    PHOTO_URL = ["https://telegra.ph/file/b925c3985f0f325e62e17.jpg", "https://telegra.ph/file/4211fb191383d895dab9d.jpg"]
    SUPPORT_CHAT = "Collect_em_support"
    UPDATE_CHAT = "Collect_em_support"
    BOT_USERNAME = "Tokusatsu_Catchet_Bot"
    CHARA_CHANNEL_ID = "-1005989382135"
    api_id = 26626068
    api_hash = "bf423698bcbe33cfd58b11c78c42caa2"

    
class Production(Config):
    LOGGER = True


class Development(Config):
    LOGGER = True
