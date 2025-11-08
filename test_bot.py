from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup
import asyncio

# To'g'ridan token
API_TOKEN = '8370378544:AAERuYRCluTK4BEt_prBWRoJzsrIUhRE8vc'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Webhook ni o'chirish
async def delete_webhook():
    await bot.delete_webhook(drop_pending_updates=True)
# 100 ta test savoli
questions = [
    {
        "savol": "1. Ata-analar májilisi ótkeriwde birinshi ámelge asırılatuǵın jumıs ne?",
        "variantlar": ["A) Májilis rejesin dúziw", "B) Shaqirtırıwlar jazıw", "C) Bólmeni tayarlaw", "D) Májilis ótkeriw usılın tańlaw"],
        "javob": "A"
    },
    {
        "savol": "2. V Klastaǵı barlıq tárbiyalıq tásirdi shólkemlestiriwshi aǵartıwshılıq xızmetkeri kim?",
        "variantlar": ["A) Klass basshısı", "B) Muģallim", "C) Tárbiya isleri boyinsha direktor orınbasarı", "D) Tárbiyashı"],
        "javob": "A"
    },
    {
        "savol": "3. 'Tárbiya úsh nársege mútájlik sezedi: talantqa, ilimge, shınıǵıwǵa' hikmet avtorı kim?",
        "variantlar": ["A) Sokrat", "B) M.Behbudiy", "C) A.Avloniy", "D) A. Nawayı"],
        "javob": "C"
    },
    {
        "savol": "4. Tárbiyalıq jumıs procesinde ámelge asırılatuǵın sayaxatlar, olimpiada hám dógerekler qaysı jumıs usılına kiredi?",
        "variantlar": ["A) Ámeliy", "B) Awızeki", "C) Kórgizbeli", "D) Interaktiv"],
        "javob": "A"
    },
    {
        "savol": "5. Klass basshısı ata-analar menen birgelikte qaysı jumıs formasınan kóbirek paydalanadı?",
        "variantlar": ["A) Ǵalabalıq túrdegi jumis túri", "B) Topar tárizindegi jumis forması", "C) Jeke tártiptegi jumis túri", "D) Ata-analarǵa pedagogikalıq bilim beriw forması"],
        "javob": "A"
    },
    {
        "savol": "6. 'Kamalak' balalar shólkemi qashan shólkemlestirilgen?",
        "variantlar": ["A) 2001-jil 23-may", "B) 2002-jil 26-mart", "C) 2003-jil 22-iyun", "D) 2000-jil 24-may"],
        "javob": "B"
    },
    {
        "savol": "7. 'Jaslar awqamı shólkemi' qashan shólkemlestirilgen?",
        "variantlar": ["A) 2017-jil 30-iyun", "B) 2002-jil 26-mart", "C) 2017-jil 5-iyun", "D) 2003-jil 22-iyun"],
        "javob": "A"
    },
    {
        "savol": "8. 'Ádep-ikramlılıq' degende neni túsinesiz?",
        "variantlar": ["A) Jámiyette qabil etilgen insan minez-qulqı normalarınıń jıyındısı", "B) Insannıń óz abırayın qádirlew", "C) Ata-anaǵa húrmet", "D) Gazeta, jurnal oqiw"],
        "javob": "A"
    },
    {
        "savol": "9. Shınıqtırıw metodı tárbiya metodlarınıń qaysı toparına kiredi?",
        "variantlar": ["A) Sociallıq minez-qulıq tájiriybesin qáliplestiriw metodları", "B) Jámiyetlik sananı qáliplestiriw metodları", "C) Ózin-ózi tárbiyalaw metodları", "D) Intervyu metodı"],
        "javob": "A"
    },
    {
        "savol": "10. Shańaraq, máhálle, mektep birge islesiwi koncepciyasında shańaraqtıń birinshi gezektegi wazıypası ne?",
        "variantlar": ["A) Shańaraqta salamat ortalıqtı jaratıw", "B) Ekonomikalıq jaqtan támiyinlew", "C) Oqıtıw", "D) Kásip-óner úyretiw"],
        "javob": "A"
    },
    {
        "savol": "11. 'Kishipeyil adamlar kóp sóylewden qashadı...' degen sózler kimge tiyisli?",
        "variantlar": ["A) A.Nawayı", "B) A.Avloniy", "C) Ibn Sino", "D) J.J.Russo"],
        "javob": "A"
    },
    {
        "savol": "12. Shaxs qáliplesiwine tásir etiwshi faktorlar durıs kórsetilgen juwaptı tabıń:",
        "variantlar": ["A) Násil-násil, sociallıq ortalıq, tálim-tárbiya, pedagogikalıq jámáát, ata-ana", "B) Bilimlendiriw orayı, Xalıq bilimlendiriw basqarması", "C) Shańaraq, MTO, mektep, máhálle, MTO", "D) MTM, uliwma bilim beriw mektebi, AL, PJK, JOO"],
        "javob": "A"
    },
    {
        "savol": "13. 'Men ayrıqsha baha izinen quwıwday aqmaqlıq haqqında...' sózi kimge tiyisli?",
        "variantlar": ["A) Suxomlinskiy", "B) A.Avloniy", "C) Komenskiy", "D) Ushinskiy"],
        "javob": "A"
    },
    {
        "savol": "14. 'Ilim ibadattan abzalıraq' - bul ne?",
        "variantlar": ["A) Xádis", "B) Hikmet", "C) Naqıl", "D) úgit"],
        "javob": "A"
    },
    {
        "savol": "15. Túrkiy tilde dóretilgen dáslepki tálim-tárbiya shıǵarması qaysı?",
        "variantlar": ["A) Qutadǵu Bilig", "B) 'Devonu luǵotit turk'", "C) Xibatul haqoyiq", "D) Mahbub ul-qulub"],
        "javob": "A"
    },
    {
        "savol": "16. 'Kim almasa ómirden tálim oǵan úyrete almas hesh bir muǵallim' - bul kimniń pikiri?",
        "variantlar": ["A) Rudakiy", "B) Aristotel", "C) Farabiy", "D) Ibn Sino"],
        "javob": "A"
    },
    {
        "savol": "17. 'Tálim-tárbiya sóz hám úyreniw menen ǵana ámelge asırıladı...' degen allama kim?",
        "variantlar": ["A) Farabiy", "B) Ibn Sino", "C) Saadiy", "D) Jámiy"],
        "javob": "A"
    },
    {
        "savol": "18. Klass jıynalıslarınıń birinshi túri?",
        "variantlar": ["A) Jıynalıs-tartıs", "B) Ámeliy jıynalıslar", "C) Shólkemlestiriw tematikalıq jiynalısları", "D) Juwmaqlawshı jiynalıslar"],
        "javob": "C"
    },
    {
        "savol": "19. Tárbiyalıq rejelerdi qalay rejelestiriw maqul?",
        "variantlar": ["A) Oqiw jili ushin", "B) Shereklik", "C) Yarım oqiw jılı ushin", "D) Háptelik"],
        "javob": "A"
    },
    {
        "savol": "20. 'shaxs ruwxıy hám aqılıy dúnyasınıń jıyındısı bolıp tabıladı' gúrrińindegi bos orınǵa durıs sózdi tabıń:",
        "variantlar": ["A) Mánawiyat", "B) Tárbiya", "C) Til, din, úrp-ádetler", "D) Aǵartıwshılıq"],
        "javob": "A"
    },
    {
        "savol": "21. Bala shaxsınıń rawajlanıwına tásir etiwshi faktorlar?",
        "variantlar": ["A) Tálim-tárbiya, násillik, ortalıq", "B) Tálim-tárbiya, násillik", "C) Ortalıq, tálim-tárbiya", "D) Tárbiyalıq wazıypalardıń anıqlıǵı"],
        "javob": "A"
    },
    {
        "savol": "22. Balanı fizikalıq tárbiyalaw hám ádep-ikramlılıq tárbiyası beriw qay jerden baslanadı?",
        "variantlar": ["A) Shańaraqta", "B) Máhállede", "C) Mektepte", "D) Tárbiya procesinde"],
        "javob": "A"
    },
    {
        "savol": "23. Búgingi kúnde shańaraqta bala tárbiyasında tiykarınan nelerge itibar beriw kerek?",
        "variantlar": ["A) Bazar qatnasıqlarına say bilim", "B) Perzentlerge tereń bilim beriw", "C) Ekonomikalıq túsinikler beriw", "D) Bos waqıtların duris shólkemlestiriw"],
        "javob": "B"
    },
    {
        "savol": "24. Ekologiyalıq tárbiyanıń maqseti ne?",
        "variantlar": ["A) Ana tábiyatqa múnásibet ádebin qáliplestiriw", "B) Tábiyattı qorǵaw", "C) Qorshagan ortalıqtı saqlaw", "D) Ekologiyalıq qáwipti azaytıw"],
        "javob": "A"
    },
    {
        "savol": "25. Muǵallimniń oqıwshıǵa qoyǵan talapları nelerge baǵdarlanǵan?",
        "variantlar": ["A) Juwapkershilik hám belsendilikti arttırıw", "B) Sabaq qaldırmaw", "C) Sabaqtı aqırına shekem tıńlaw", "D) Ádepti saqlaw"],
        "javob": "A"
    },
    {
        "savol": "26. Ertek hám dástanlar bala tárbiyasına qanday tásir kórsetedi?",
        "variantlar": ["A) Hár tárepleme jetik etip tárbiyalawda tiykarǵı faktor", "B) Watandı súyiwshilik ruwxında tárbiyalaydı", "C) Ata-anaǵa húrmet sezimin arttıradı", "D) Pedagogikalıq ideyalardı bekkemleydi"],
        "javob": "A"
    },
    {
        "savol": "27. Topar basshısı qaysı pánlerden jaqınnan xabardar bolıwı lazım?",
        "variantlar": ["A) Anatomiya, fiziologiya, mektep gigienası", "B) Fiziologiya hám gigiena", "C) Biologiya hám anatomiya", "D) Fiziologiya hám psixologiya"],
        "javob": "A"
    },
    {
        "savol": "28. Topar basshısı jumısında tiykarǵı oraylıq wazıypa ne esaplanadı?",
        "variantlar": ["A) Oqıwshılar jámáátin qáliplestiriw", "B) Tárbiya usıllarınan paydalanıw", "C) Qábiletli oqıwshılardı anıqlaw", "D) Dóretiwshilik dástúrler jaratıw"],
        "javob": "A"
    },
    {
        "savol": "29. Topar basshısı jumısın kim basqaradı?",
        "variantlar": ["A) Ruwxıylıq isleri boyinsha direktor orınbasarı", "B) Mektep direktorı", "C) Oqiw isleri boyinsha direktor orinbasarı", "D) Klass basshıları keńesi"],
        "javob": "A"
    },
    {
        "savol": "30. Topar tárbiyalıq saatın ótkeriw usılları qaysılar?",
        "variantlar": ["A) Sáwbetlesiw, ushırasıwlar, jańalıqlar menen tanıstırıw", "B) Tema boyinsha saxna kórinisleri", "C) Shayırlar menen sáwbet", "D) Tartısıwlar"],
        "javob": "A"
    },
       {
        "savol": "31. Ámir Temur násiyatlarında jaslardı qanday bolıwǵa shaqıradı?",
        "variantlar": ["A) Ádalatlı boliwga", "B) Watandı súyiwge", "C) Bilimli bolıwǵa", "D) Miynet súyiwshi boliwga"],
        "javob": "A"
    },
    {
        "savol": "32. Tárbiyası jaman oqıwshılar menen islesiwde eń nátiyjeli usıl qaysı?",
        "variantlar": ["A) Jeke sóylesiw", "B) Xoshametlew", "C) Jaza", "D) Jámáát arqalı tásir"],
        "javob": "A"
    },
    {
        "savol": "33. Komanda degen ne?",
        "variantlar": ["A) Maqsetleri bir bolgan birlesken topar", "B) Jana dóretiwshilik pikirlerge iye bolgan topar", "C) 4-5 adamnan ibarat jámáát", "D) Oqıwshılar birlespesi"],
        "javob": "A"
    },
    {
        "savol": "34. Mektep direktorınıń wazıypaları nelerden ibarat?",
        "variantlar": ["A) Oqiw-tárbiya procesin rejelestiredi, shólkemlestiredi hám qadaǵalaydı", "B) Pedagoglar ushin sharayat jaratadi", "C) Mektep fondı qarjısın qadaǵalaydı", "D) Miynet procesin quraydı"],
        "javob": "A"
    },
    {
        "savol": "35. Mektep jumıs rejesiniń tiykarǵı túrleri?",
        "variantlar": ["A) Keleshek reje, jillıq reje, aǵımdaǵı reje", "B) Aǵımdaǵı hám jıllıq reje", "C) Direktor hám orinbasar rejeleri", "D) Klass basshısı hám pán dógerekleri rejeleri"],
        "javob": "A"
    },
    {
        "savol": "36. Mektepte ata-analar jámáátiniń eń joqarı uyımı?",
        "variantlar": ["A) Ata-analar keńesi (komiteti)", "B) Pedagogikalıq keńes", "C) Mektep jámiyetlik keńesi", "D) Klass jıynalısı"],
        "javob": "A"
    },
    {
        "savol": "37. Mektepten tısqarı jumıslarda anıq maqsetke qalay erisiledi?",
        "variantlar": ["A) Tárbiyalıq jumıslardı anıq rejelestiriw arqalı", "B) Jumıstı analizlew arqalı", "C) Ata-analar menen ushırasıwlar arqalı", "D) Klass basshıları jıynalısı arqalı"],
        "javob": "A"
    },
    {
        "savol": "38. Mektepten tıs tárbiyalıq jumıslar degen ne?",
        "variantlar": ["A) Oqıwshılardı sabaqtan bos waqıtlarındaǵı tárbiyalıq procesti tolıqtıradı hám keńeytedi", "B) Óz betinshe bilim alıwǵa úyretedi", "C) Balalarda dóretiwshilikti rawajlandıradı", "D) Oqıwshılardı baqlaydı"],
        "javob": "A"
    },
    {
        "savol": "39. Mekteptiń ózin-ózi basqarıwında qanday shólkem tiykarǵı orında turadı?",
        "variantlar": ["A) Oqıwshılar komitetleri", "B) Ata-analar komiteti", "C) Metodikalıq birlespe", "D) Oqıtıwshılar keńesi"],
        "javob": "A"
    },
    {
        "savol": "40. Maqsetke, nátiyjege barıw jolı degen túsinik ne?",
        "variantlar": ["A) Metod", "B) Texnologiya", "C) Usıl", "D) Metodika"],
        "javob": "A"
    },
    {
        "savol": "41. Ǵárezsiz Ózbekstan jasların tárbiyalawda nelerden paydalanıw múmkin?",
        "variantlar": ["A) Uliwma insanıylıq qádiriyatlar, milliy úrp-ádetler", "B) Tek diniy bilimler", "C) Mádeniyat arqalı", "D) Pikir almasıw"],
        "javob": "A"
    },
    {
        "savol": "42. 'Qutadǵu bilig' shıǵarması ne ushın dańqqa erisken?",
        "variantlar": ["A) Túrli pánlerge tiyisli pikirlerdi bayan etkeni ushin", "B) Sociallıq qatlamlardı kórsetkeni ushin", "C) Ádebiy shiǵarma sipatında belgili", "D) Múnásibet mádeniyatın úyretkeni ushin"],
        "javob": "A"
    },
    {
        "savol": "43. Oqıwshı shaxsın anıqlaw usılları?",
        "variantlar": ["A) Awızeki soraw-juwap", "B) Anketa toltırıw", "C) Mektep basshısı arqalı", "D) Test alıw"],
        "javob": "B"
    },
    {
        "savol": "44. Oqıwshılardı úyreniwdiń eń nátiyjeli usılı?",
        "variantlar": ["A) Baqlaw", "B) Sáwbetlesiw", "C) Anketa", "D) Test"],
        "javob": "A"
    },
    {
        "savol": "45. Bilimlendiriw haqqındaǵı nızamnıń tiykarǵı maqseti ne?",
        "variantlar": ["A) Bilimlendiriwdiń úzliksizligin támiyinlew", "B) Milliy model jaratıw", "C) Ǵárezsiz pikirdi rawajlandırıw", "D) Bilimlendiriwdi komplekslestiriw"],
        "javob": "A"
    },
    {
        "savol": "46. 'Sociallıq-ruwxıy ortalıqtı salamatlandırıw haqqında'ǵı qarar qashan qabıl etilgen?",
        "variantlar": ["A) 1998-jil 26-mart", "B) 1999-jil 4-yanvar", "C) 1997-jil 10-aprel", "D) 1998-jil 26-aprel"],
        "javob": "A"
    },
    {
        "savol": "47. Ózbek shańaraǵınıń abırayın támiyinleytuǵın faktorlar?",
        "variantlar": ["A) Tazalıq, tártiplilik, saqıylıq, tınısh-tatıwlıq", "B) Abadanlıq", "C) Tinishliq hám miynet súygishlik", "D) Aktiv puqaralıq"],
        "javob": "A"
    },
    {
        "savol": "48. Shańaraq qurıwdan maqset ne?",
        "variantlar": ["A) Perzent tuwıw hám jámiyettiń dawamlılıǵın támiyinlew", "B) Abadanlıq jaratıw", "C) Salamat ortalıq quriw", "D) Jámiyette úlgi boliw"],
        "javob": "A"
    },
    {
        "savol": "49. Shańaraq tárbiyasında eń áhmietli baǵdar?",
        "variantlar": ["A) Ádep-ikramlılıq tárbiya", "B) Miynet tárbiyası", "C) Estetikalıq tárbiya", "D) Dene tárbiyası"],
        "javob": "A"
    },
    {
        "savol": "50. Estetikalıq tárbiya degende ne túsiniledi?",
        "variantlar": ["A) Gózzallıqtı ańlaw, estetikalıq talǵam hám sezimlerdi qáliplestiriw", "B) Kórkem tárbiya menen tanısıw", "C) Pikir almasıw mádeniyatın rawajlandırıw", "D) Tábiyattı súyiwge úyretiw"],
        "javob": "A"
    },
    {
        "savol": "51. Shańaraqtıń kommunikativ wazıypası neni ańlatadı?",
        "variantlar": ["A) Shańaraq agzalarınıń óz ara pikirlesiw hám túsiniw mútájligin qanaatlandırıw", "B) Ruwxiy járdem kórsetiw", "C) Miynet qábiletin tiklew", "D) Mádeniy baylanıslardı bekkemlew"],
        "javob": "A"
    },
    {
        "savol": "52. Shańaraqtıń regulyativ wazıypası ne?",
        "variantlar": ["A) Shańaraq aǵzaları arasındaǵı qatnasıqlardı basqarıw sisteması", "B) Ruwxiy quwatti tiklew", "C) Sırtqı qatnasıqlardı tártipke salıw", "D) Sırtqı baylanıslardı jolǵa qoyiw"],
        "javob": "A"
    },
    {
        "savol": "53. Shańaraqtıń rekreaciyalıq wazıypası qanday?",
        "variantlar": ["A) Shańaraq agzalarına fizikalıq, ruwxiy hám psixologiyalıq járdem kórsetiw", "B) Ruwxiy ortalıqtı jaratıw", "C) Jınısıy tárbiyanı qáliplestiriw", "D) Salamatlastırıw"],
        "javob": "A"
    },
    {
        "savol": "54. Shańaraqtıń relaksaciya funkciyası neden ibarat?",
        "variantlar": ["A) Ruwxıy, fizikalıq kúshti, miynet qábiletin qayta tiklew", "B) Dem alıwdı shólkemlestiriw", "C) Óz ara baylanıs", "D) Ruwxiy teńsalmaqlılıqtı saqlaw"],
        "javob": "A"
    },
    {
        "savol": "55. Shańaraqlıq tárbiyanı jetilistiriwdiń eń áhmietli faktorı ne?",
        "variantlar": ["A) Shańaraqta salamat ortalıqtı jaratıw", "B) Perzentlerge kóp itibar beriw", "C) Balalarga órnek boliw", "D) Milliy qádiriyatlardı úyreniw"],
        "javob": "A"
    },
    {
        "savol": "56. Muǵallimniń oqıwshılardı basqarıw usılları qaysılar?",
        "variantlar": ["A) Avtoritar, demokratiyalıq, liberal", "B) Liberal, házil-dálkek, aralıq", "C) Demokratiyalıq, qatań, aralıq", "D) Avtoritar, májbúriy, xoshametlewshi"],
        "javob": "A"
    },
    {
        "savol": "57. Oqıwshılar ata-anası menen islewde neler talap etiledi?",
        "variantlar": ["A) Izleniwshilik, qatań itibar, kommunikativlik", "B) Tek pedagogikalıq pikirlesiw", "C) Klass jámááti qadaǵalawi", "D) Ata-analardıń belsendiligi"],
        "javob": "A"
    },
    {
        "savol": "58. Ata-ana ushın pedagogikalıq bilim neden baslanadı?",
        "variantlar": ["A) Balanı úyreniwden", "B) Tárbiya procesinen", "C) Pedagogikalıq ádebiyatlardan", "D) Shańaraqtı úyreniwden"],
        "javob": "A"
    },
    {
        "savol": "59. Ata-analar ushın arnalǵan lekciyanıń áhmieti qanday?",
        "variantlar": ["A) Tálim-tárbiya, milliy ideologiya qáliplestiriwge xizmet etedi", "B) Tek perzent tárbiyasın sáwlelendiredi", "C) Shańaraq temasında sáwbetler shólkemlestiredi", "D) Sociallıq xizmetti rawajlandıradı"],
        "javob": "A"
    },
    {
        "savol": "60. Pedagogikalıq jumıs penen shuǵıllanıw huqıqı qaysı nızamda berilgen?",
        "variantlar": ["A) 'Bilimlendiriw haqqında'ǵı Nızamnıń 5-statyasında", "B) 6-statyasında", "C) Konstituciyanıń 18-statyasında", "D) Konstituciyanıń 6-statyasında"],
        "javob": "A"
    },
    {
        "savol": "61. Pedagogikalıq lekciya degende ne túsiniledi?",
        "variantlar": ["A) Pedagogikalıq bilim beriwdiń belgili forması", "B) Pikir almasıw", "C) Ádep-ikramlı immunitetti qáliplestiriw", "D) Ruwxiy sáwbet"],
        "javob": "A"
    },
    {
        "savol": "62. Pedagogikalıq takt degen ne?",
        "variantlar": ["A) Muģallimniń oqiwshiga tásir etiwdegi muwapıqlıq ólshemi", "B) Oqıwshı iskerligin basqarıw principi", "C) Pedagogtıń jaqınlasıw mádeniyatı", "D) Sistemalı baylanıs"],
        "javob": "A"
    },
    {
        "savol": "63. Tómendegi pazıyletlerdiń qaysısı insan ushın eń joqarı pazıylet?",
        "variantlar": ["A) Watansúyiwshilik", "B) Miynet súygishlik", "C) Bilimdanlıq", "D) Qatańlıq"],
        "javob": "A"
    },
    {
        "savol": "64. Russo balanıń jas ózgesheliklerin esapqa alıp tárbiyanı neshe dáwirge bóledi?",
        "variantlar": ["A) 4", "B) 3", "C) 2", "D) 5"],
        "javob": "A"
    },
    {
        "savol": "65. Jámáátte shaxstı tárbiyalaw ne ushın zárúr?",
        "variantlar": ["A) Jámáátte jasaw hám islewge úyretiw ushın", "B) Qarama-qarsılıqlardı jeńiw ushin", "C) Jámiyetlik ruwxtı sindiriw ushin", "D) Belsendilikti arttırıw ushin"],
        "javob": "A"
    },
    {
        "savol": "66. Klass tárbiyalıq jumıs rejeleri qalay dúziledi?",
        "variantlar": ["A) Jıllıq", "B) Shereklik", "C) Háptelik", "D) Kúndelikli"],
        "javob": "A"
    },
    {
        "savol": "67. Klass ata-analar jıynalısınıń birinshi túri qanday?",
        "variantlar": ["A) Shólkemlestiriw jiynalısı", "B) Ámeliy jıynalıs", "C) Gezekten tis jıynalıs", "D) Juwmaqlawshı jiynalıs"],
        "javob": "A"
    },
    {
        "savol": "68. Klass basshısı jumısında tiykarǵı oraylıq wazıypa ne?",
        "variantlar": ["A) Oqıwshılar jámáátin qáliplestiriw", "B) Tárbiya metodların tańlaw", "C) Bilimlendiriwdi shólkemlestiriw", "D) Ruwxiy islerdi rejelestiriw"],
        "javob": "A"
    },
    {
        "savol": "69. Klass basshısınıń ata-analar menen birgeliktegi jumıs usılı?",
        "variantlar": ["A) Ilimiy-ámeliy konferenciyalar, kesheler ótkeriw", "B) Oqıwshılardı baqlaw", "C) Sabaqtı baqlaw", "D) Xizmetti bahalaw"],
        "javob": "A"
    },
    {
        "savol": "70. Óz-ara pikir alısıw faktorları qaysılar?",
        "variantlar": ["A) Isendiriw, tásir etiw, eliklew", "B) Pikir almasıw hám pikir talas", "C) Informaciya almasıwı", "D) Óz ara baylanıs"],
        "javob": "A"
    },
    {
        "savol": "71. 'Tárbiya biz ushın ya ómir ya ólim máselesi' degen sózler kimge tiyisli?",
        "variantlar": ["A) A.Avloniy", "B) S.Ayniy", "C) A. Nawayı", "D) Ibn Sino"],
        "javob": "A"
    },
    {
        "savol": "72. Klass basshısınıń jeke tártipte alıp baratuǵın jumısı nege qaratılǵan?",
        "variantlar": ["A) Oqıwshını ózin-ózi tárbiyalawǵa tartıw", "B) Sabaqqa tayarlaw", "C) Ata-analar menen ushirasiw", "D) Bahalaw"],
        "javob": "A"
    },
    {
        "savol": "73. Klass basshısı birinshi gezekte qanday jumıstı ámelge asıradı?",
        "variantlar": ["A) Oqıtıwshılar hám oqıwshılar iskerligin muwapıqlastıradı", "B) Xizmetti analizleydi", "C) Reje dúzedi", "D) Bahalaydı"],
        "javob": "A"
    },
    {
        "savol": "74. Klass hám mektepten tısqarı tárbiyalıq jumıslar koncepciyası qashan islep shıǵılǵan?",
        "variantlar": ["A) 1993-jil mart", "B) 1996-jil aprel", "C) 2001-jil sentyabr", "D) 1998-jil aprel"],
        "javob": "A"
    },
    {
        "savol": "75. Klass basshısı bolıw ushın oqıtıwshılıq stajı qansha bolıwı kerek?",
        "variantlar": ["A) 3 jil", "B) 5 jil", "C) 7 jil", "D) 10 jil"],
        "javob": "A"
    },
    {
        "savol": "76. Klass tárbiyalıq saatın ótkeriw usılları qanday?",
        "variantlar": ["A) Sáwbet, ushırasıwlar, janlı pikirlesiw, jańalıqlar menen tanıstırıw", "B) Saxna kórinisleri", "C) Tartıslar", "D) Jazba tapsırmalar"],
        "javob": "A"
    },
    {
        "savol": "77. Klass tárbiyalıq saatları neshe basqıshtan ibarat?",
        "variantlar": ["A) 3 basqish: bilim beriwshi, bahalawshi, bagdarlawshı", "B) 2-basqish: tayarlaw hám juwmaqlaw", "C) 4 basqish", "D) 6 basqish"],
        "javob": "A"
    },
    {
        "savol": "78. Insanıylıq sóziniń mánisi ne?",
        "variantlar": ["A) Insanǵa ǵamxorlıq etiw, insan qádirin ańlaw", "B) Ádillikti saqlaw", "C) Húrmet kórsetiw", "D) Tinishliqti saqlaw"],
        "javob": "A"
    },
    {
        "savol": "79. Klass tısqarı jumıslardı qamtıp alǵan dógerekler qaysılar?",
        "variantlar": ["A) Ilim, sport, kórkem háweskerlik, agash ustashılıq dógerekleri", "B) Matematika, fizika, ximiya", "C) Sport hám kórkem óner", "D) Texnikalıq hám sociallıq dógerekler"],
        "javob": "A"
    },
    {
        "savol": "80. Klasstan tıs oqıw degen ne?",
        "variantlar": ["A) Sabaqlıqlardan tısqarı ádebiyatlardan paydalanıp oqiw", "B) Óz betinshe bilim alıw", "C) Qosimsha shınıǵiwlar", "D) Ashiq sabaqlar"],
        "javob": "A"
    },
    {
        "savol": "81. Sabaqtan tısqarı oqıw sabaqları qashan shólkemlestirilgen?",
        "variantlar": ["A) 1959-jılı", "B) 1949-jilda", "C) 1925-jili", "D) 1991-jili"],
        "javob": "A"
    },
    {
        "savol": "82. Klass basshısı qanday usılda tájiriybe arttıradı?",
        "variantlar": ["A) Malaka asırıw institutlarında qısqa múddetli kurslarda", "B) Óz betinshe oqiw", "C) Internet arqalı", "D) Tájiriybe almasıp"],
        "javob": "A"
    },
    {
        "savol": "83. Klass hám mektepten tıs jumıslardıń tásiri nelerge baylanıslı?",
        "variantlar": ["A) Oqiw procesin shólkemlestiriw dárejesine", "B) Xizmet nátiyjelerine", "C) Oqıwshılar sanına", "D) Oqıtıwshılar tájiriybesine"],
        "javob": "A"
    },
    {
        "savol": "84. Tárbiya sóziniń mánisi ne?",
        "variantlar": ["A) Ósiw, biyikke shıǵıw, kamalǵa keliw", "B) Ruwxiy ósiw", "C) Fizikalıq jetilisiw", "D) Bilim aliw"],
        "javob": "A"
    },
    {
        "savol": "85. Tárbiya metodlarınıń nátiyjeliligi nelerge baylanıslı?",
        "variantlar": ["A) Duris metod tańlawǵa", "B) Pedagogikalıq tájiriybege", "C) Nátiyjeni ólshewge", "D) Temaga baylanıslılıqqa"],
        "javob": "A"
    },
    {
        "savol": "86. Tárbiya kórkem óneri degende ne túsiniledi?",
        "variantlar": ["A) Balalardı súyiw óneri", "B) Duris metod qollaw", "C) Ádep-ikramlılıq dereklerin kórsetiw", "D) Pikir oyatıw"],
        "javob": "A"
    },
    {
        "savol": "87. Tárbiyashı hám tárbiyalanıwshılardıń birgeliktegi jumısı ne dep ataladı?",
        "variantlar": ["A) Tárbiya procesi", "B) Tárbiya nızamı", "C) Tárbiya qaǵıydası", "D) Tárbiya usılı"],
        "javob": "A"
    },
    {
        "savol": "88. 'Tárbiya biz ushın eń joqarı másele' degen pikir kimge tiyisli?",
        "variantlar": ["A) A.Avloniy", "B) Komenskiy", "C) Nawayı", "D) Behbudiy"],
        "javob": "A"
    },
    {
        "savol": "89. Tárbiya sistemasında eń áhmietli faktor ne?",
        "variantlar": ["A) Shaxs kamalına tásir etiwshi ortalıq", "B) Pedagog xizmeti", "C) Bilimlendiriw sapası", "D) Ata-ananıń bilim dárejesi"],
        "javob": "A"
    },
    {
        "savol": "90. Tárbiyalıq jumıslardı rejelestiriwde neler áhmietli?",
        "variantlar": ["A) Maqset, wazıypa, forma, metod hám qurallardi anıqlaw", "B) Tek forma tańlaw", "C) Pikir almasıw", "D) Sınaq nátiyjeleri"],
        "javob": "A"
    },
    {
        "savol": "91. Tárbiyalıq jumıslardıń tiykarǵı maqseti ne?",
        "variantlar": ["A) Shaxstı hár tárepleme jetilistiriw", "B) Bilim beriw", "C) Jámáátlik jumıstı rawajlandırıw", "D) Oqıwshılardı baqlaw"],
        "javob": "A"
    },
    {
        "savol": "92. Tárbiyalıq jumıslardı shólkemlestiriwde eń áhmietli faktor ne?",
        "variantlar": ["A) Tárbiyalıq ortalıq", "B) Oqıtıwshı qábileti", "C) Mektep jaylasıwı", "D) Klass muģdarı"],
        "javob": "A"
    },
    {
        "savol": "93. Tárbiya procesiniń bas qatnasıwshısı kim?",
        "variantlar": ["A) Muģallim (klass basshısı)", "B) Direktor", "C) Oqıwshılar", "D) Máhálle baslıǵı"],
        "javob": "A"
    },
    {
        "savol": "94. Tárbiyalıq ilajlardı bahalawda eń áhmietli kriteriya ne?",
        "variantlar": ["A) Oqıwshılarda unamlı ózgeristiń bar ekenligi", "B) Ilaj qatnasıwshıları sanı", "C) Ilajģa sarplangan waqit", "D) Ilajdıń teması"],
        "javob": "A"
    },
    {
        "savol": "95. Tárbiyalıq jumıslardıń nátiyjeliligin arttırıw ushın neler zárúr?",
        "variantlar": ["A) Jámáát, ata-ana, máhálle birge islesiwi", "B) Kóbirek ilaj ótkeriw", "C) Qadaǵalawdi kúsheytiw", "D) Esabatlar tayarlaw"],
        "javob": "A"
    },
    {
        "savol": "96. Mekteptegi ruwxıy-aǵartıwshılıq jumıslardıń tiykarı nege tayanadı?",
        "variantlar": ["A) Milliy qádiriyatlar hám uliwma insanıylıq ideyalar", "B) Mámleketlik bagdarlama", "C) Jana pedagogikalıq texnologiyalar", "D) Ekonomikalıq reformalar"],
        "javob": "A"
    },
    {
        "savol": "97. Oqıwshılardı miynet súygishlik ruwxında tárbiyalaw ushın ne zárúr?",
        "variantlar": ["A) Ámeliy shinigiwlar hám miynet sabaqları", "B) bayanatlar", "C) Jarıslar", "D) Kórgizbeler"],
        "javob": "A"
    },
    {
        "savol": "98. Tárbiyalıq jumıslar nátiyjeliligin asırıwshı tiykarǵı faktor?",
        "variantlar": ["A) Muģallimniń jeke úlgisi", "B) Sabaqlar sanı", "C) Ata-analar jıynalısı", "D) Qadaǵalaw analizi"],
        "javob": "A"
    },
    {
        "savol": "99. Jańa pedagogikalıq texnologiyalardı tárbiyalıq jumısta qollanıwdıń maqseti?",
        "variantlar": ["A) Oqıwshı aktivligin arttırıw hám óz betinshe pikirlewge úyretiw", "B) Sabaqtı tez juwmaqlaw", "C) Ilajlardı qısqartıw", "D) Bahalaw sistemasın ózgertiw"],
        "javob": "A"
    },
    {
        "savol": "100. Tárbiyalıq jumıslar metodikasınıń tiykarǵı principi ne?",
        "variantlar": ["A) Tirishilik penen baylanıslılıq hám izbe-izlik", "B) Pikir erkinligi", "C) Sınaw hám qátelik", "D) Ilajlar sanı"],
        "javob": "A"
    
    }
]

user_data = {}

@dp.message(Command("start"))
async def start_command(message: Message):
    user_id = message.from_user.id
    user_data[user_id] = {
        "state": "ism_sorash",
        "index": 0, 
        "score": 0, 
        "total": len(questions),
        "ism": "",
        "familiya": "",
        "kurs": ""
    }
    
    await message.answer(
        "👋 **Assalomu alaykum!**\n\n"
        "🤝 **Xush kelibsiz!**\n"
        "📚 **Eleza Dauletmuratovaning 'Pedagogik Konfliktologiya' fanidan testiga xush kelibsiz!**\n\n"
        "📝 Iltimos, ismingizni kiriting:",
        parse_mode=ParseMode.MARKDOWN
    )

@dp.message()
async def handle_all_messages(message: Message):
    user_id = message.from_user.id
    
    if user_id not in user_data:
        await message.answer("Iltimos, /start buyrug'ini bosing.")
        return
    
    state = user_data[user_id]["state"]
    
    if state == "ism_sorash":
        user_data[user_id]["ism"] = message.text
        user_data[user_id]["state"] = "familiya_sorash"
        await message.answer("✅ Rahmat! Endi familiyangizni kiriting:")
        
    elif state == "familiya_sorash":
        user_data[user_id]["familiya"] = message.text
        user_data[user_id]["state"] = "kurs_sorash"
        
        markup = ReplyKeyboardMarkup(
            keyboard=[
                [types.KeyboardButton(text="1-kurs"), types.KeyboardButton(text="2-kurs")],
                [types.KeyboardButton(text="3-kurs"), types.KeyboardButton(text="4-kurs")],
                [types.KeyboardButton(text="Magistr")]
            ],
            resize_keyboard=True,
            one_time_keyboard=True
        )
        
        await message.answer("🎓 Qaysi kursda o'qiysiz?", reply_markup=markup)
        
    elif state == "kurs_sorash":
        kurs = message.text
        if kurs not in ["1-kurs", "2-kurs", "3-kurs", "4-kurs", "Magistr"]:
            await message.answer("Iltimos, quyidagi kurslardan birini tanlang:")
            return
            
        user_data[user_id]["kurs"] = kurs
        user_data[user_id]["state"] = "test_tayyor"
        
        ism = user_data[user_id]["ism"]
        familiya = user_data[user_id]["familiya"]
        
        await message.answer(
            f"🎉 **Rahmat, {ism} {familiya}!**\n\n"
            f"📋 **Ma'lumotlaringiz:**\n"
            f"• 👤 Ism: {ism}\n"
            f"• 📝 Familiya: {familiya}\n"
            f"• 🎓 Kurs: {kurs}\n\n"
            f"📚 **Test haqida:**\n"
            f"• Fan: Pedagogik Konfliktologiya\n"
            f"• O'qituvchi: Eleza Dauletmuratova\n"
            f"• Savollar soni: {len(questions)} ta\n"
            f"• Vaqt: 45-60 daqiqa\n\n"
            f"**Testni boshlash uchun 'Testni boshlash' tugmasini bosing**",
            reply_markup=ReplyKeyboardMarkup(
                keyboard=[[types.KeyboardButton(text="Testni boshlash")]],
                resize_keyboard=True
            ),
            parse_mode=ParseMode.MARKDOWN
        )
        
    elif state == "test_tayyor" and message.text == "Testni boshlash":
        user_data[user_id]["state"] = "test_jaryoni"
        user_data[user_id]["index"] = 0
        user_data[user_id]["score"] = 0
        
        ism = user_data[user_id]["ism"]
        familiya = user_data[user_id]["familiya"]
        kurs = user_data[user_id]["kurs"]
        
        await message.answer(
            f"🎯 **Test boshlandi!**\n\n"
            f"👤 **Talaba:** {ism} {familiya}\n"
            f"🎓 **Kurs:** {kurs}\n"
            f"📚 **Fan:** Pedagogik Konfliktologiya\n\n"
            f"📖 **Omad tilaymiz!**",
            reply_markup=types.ReplyKeyboardRemove(),
            parse_mode=ParseMode.MARKDOWN
        )
        await send_question(message.chat.id, 0)
        
    elif state == "test_jaryoni":
        await handle_test_answer(message)

async def send_question(chat_id, index):
    if index < len(questions):
        q = questions[index]
        
        buttons = []
        for v in q["variantlar"]:
            variant_harf = v[0]
            buttons.append([types.KeyboardButton(text=variant_harf)])
        
        progress = (index / len(questions)) * 100
        progress_bar = "🟩" * int(progress / 10) + "⬜" * (10 - int(progress / 10))
        
        markup = ReplyKeyboardMarkup(
            keyboard=buttons,
            resize_keyboard=True,
            one_time_keyboard=True
        )
        
        await bot.send_message(
            chat_id, 
            f"📊 **Progress:** {progress_bar} {progress:.0f}%\n"
            f"🔢 **Savol:** {index + 1}/{len(questions)}\n\n"
            f"❓ {q['savol']}\n\n" + 
            "\n".join([f"• {v}" for v in q["variantlar"]]), 
            reply_markup=markup,
            parse_mode=ParseMode.MARKDOWN
        )
    else:
        await finish_test(chat_id)

async def handle_test_answer(message: Message):
    user_id = message.from_user.id
    index = user_data[user_id]["index"]
    
    if index >= len(questions):
        return

    q = questions[index]
    user_javob = message.text.strip().upper()
    
    if user_javob in ['A', 'B', 'C', 'D']:
        if user_javob == q["javob"]:
            user_data[user_id]["score"] += 1
            await message.answer("✅ **To'g'ri!**", reply_markup=types.ReplyKeyboardRemove())
        else:
            await message.answer(
                f"❌ **Noto'g'ri!**\n"
                f"✅ To'g'ri javob: {q['javob']})", 
                reply_markup=types.ReplyKeyboardRemove()
            )

        user_data[user_id]["index"] += 1
        await send_question(message.chat.id, user_data[user_id]["index"])
    else:
        await message.answer("Iltimos, A, B, C yoki D javoblaridan birini tanlang!")

async def finish_test(chat_id):
    user_id = chat_id
    score = user_data[user_id]["score"]
    total = len(questions)
    percentage = (score / total) * 100
    
    ism = user_data[user_id]["ism"]
    familiya = user_data[user_id]["familiya"]
    kurs = user_data[user_id]["kurs"]
    
    if percentage >= 90:
        baho = "5 (A'lo) 🏆"
        tavsiya = "A'lo natija! Siz pedagogik konfliktologiya fanini juda yaxshi bilasiz!"
    elif percentage >= 75:
        baho = "4 (Yaxshi) 👍"
        tavsiya = "Yaxshi natija! Bir oz ko'proq o'qib, bilimlaringizni mustahkamlang!"
    elif percentage >= 60:
        baho = "3 (Qoniqarli) ✅"
        tavsiya = "Qoniqarli natija. Qo'shimcha o'qish va mashq qilish tavsiya etiladi."
    else:
        baho = "2 (Qoniqarsiz) ❌"
        tavsiya = "Qaytadan o'qib chiqing va yana urinib ko'ring!"
    
    await bot.send_message(
        chat_id, 
        f"🎉 **TEST TUGADI!**\n\n"
        f"👤 **Talaba:** {ism} {familiya}\n"
        f"🎓 **Kurs:** {kurs}\n"
        f"📚 **Fan:** Pedagogik Konfliktologiya\n\n"
        f"📊 **Natijalar:**\n"
        f"• To'g'ri javoblar: {score}/{total}\n"
        f"• Foiz: {percentage:.1f}%\n"
        f"• Baho: {baho}\n\n"
        f"💡 **Tavsiya:** {tavsiya}\n\n"
        f"🔄 Yangi test uchun /start ni bosing",
        reply_markup=types.ReplyKeyboardRemove(),
        parse_mode=ParseMode.MARKDOWN
    )
    user_data.pop(user_id, None)

@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "🤖 **Pedagogik Konfliktologiya Test Boti**\n\n"
        "👩‍🏫 **O'qituvchi:** Eleza Dauletmuratova\n\n"
        "📝 **Buyruqlar:**\n"
        "/start - Testni boshlash\n"
        "/help - Yordam\n\n"
        "📌 **Test qoidalari:**\n"
        "- Ism, familiya va kursni kiritasiz\n"
        "- 100 ta savoldan iborat\n"
        "- Har bir savolga A, B, C yoki D javobini tanlang\n"
        "- To'g'ri javoblar ➕1 ball"
    )

async def main():
    # Webhook ni o'chirish
    await delete_webhook()
    print("✅ Webhook o'chirildi")
    
    # Botni ishga tushirish
    await dp.start_polling(bot)

if __name__ == '__main__':
    print("🤖 Bot ishga tushdi...")
    print(f"📚 Jami savollar: {len(questions)} ta")
    print("👩‍🏫 Fan: Pedagogik Konfliktologiya")
    print("👤 O'qituvchi: Eleza Dauletmuratova")
    asyncio.run(main())