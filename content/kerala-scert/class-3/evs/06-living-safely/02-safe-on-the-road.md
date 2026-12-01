# Safe on the road
title.ml: റോഡിൽ സുരക്ഷിതരായി
objective: Walk, cross the road and travel by bus safely.
concept: road-safety
concept.name: Road safety
concept.name.ml: റോഡ് സുരക്ഷ
minutes: 6

## say
en: When there is no footpath, walk on the right side of the road, in a single line. Then you can see the vehicles coming towards you. If there is a footpath, always walk on it.
ml: നടപ്പാത ഇല്ലെങ്കിൽ റോഡിന്റെ വലതുവശത്തുകൂടി ഒറ്റവരിയായി നടക്കുക. അപ്പോൾ നിനക്ക് നേരെ വരുന്ന വാഹനങ്ങൾ കാണാം. നടപ്പാതയുണ്ടെങ്കിൽ എപ്പോഴും അതിലൂടെ നടക്കുക.
visual: picture 🚶 🚗

## say
en: The black and white stripes on the road are zebra lines. We cross the road only at the zebra lines, after looking right and left and making sure no vehicle is coming.
ml: റോഡിലെ കറുപ്പും വെളുപ്പും വരകളാണ് സീബ്രാ ലൈനുകൾ. വലത്തും ഇടത്തും നോക്കി വാഹനങ്ങൾ വരുന്നില്ല എന്ന് ഉറപ്പാക്കിയ ശേഷം സീബ്രാ ലൈനിലൂടെ മാത്രം റോഡ് മുറിച്ചുകടക്കുക.
visual: picture 🦓 🚸

## say
en: At the traffic signal, red means stop, yellow means get ready, and green means go.
ml: ട്രാഫിക് സിഗ്നലിൽ ചുവപ്പ് എന്നാൽ നിൽക്കുക, മഞ്ഞ എന്നാൽ തയ്യാറാവുക, പച്ച എന്നാൽ പോകാം.
visual: picture 🔴 🟡 🟢

## say
en: In a bus, never put your hands or head outside. Never jump into a moving bus, and get down only after it stops. Wait in a queue to get in.
ml: ബസിൽ ഒരിക്കലും കയ്യോ തലയോ പുറത്തിടരുത്. ഓടുന്ന ബസിൽ ചാടിക്കയറരുത്, ബസ് നിന്നതിന് ശേഷം മാത്രം ഇറങ്ങുക. കയറാൻ വരിയായി കാത്തുനിൽക്കുക.
visual: picture 🚌 ✋

## say
en: Accidents happen because of over speed, careless driving, and not obeying signboards and signal lights. Following traffic rules keeps everyone safe.
ml: അമിതവേഗം, അശ്രദ്ധമായ ഡ്രൈവിംഗ്, മുന്നറിയിപ്പ് ബോർഡുകളും സിഗ്നൽ ലൈറ്റുകളും അനുസരിക്കാത്തത് എന്നിവ കൊണ്ടാണ് അപകടങ്ങൾ ഉണ്ടാകുന്നത്. ട്രാഫിക് നിയമങ്ങൾ പാലിച്ചാൽ എല്ലാവരും സുരക്ഷിതരാകും.
visual: picture 🚦 ⚠️

## ask
form: choice
en: Where do we cross the road?
ml: നമ്മൾ എവിടെയാണ് റോഡ് മുറിച്ചുകടക്കേണ്ടത്?
options: at the zebra lines | anywhere we like | in front of a bus
options.ml: സീബ്രാ ലൈനിൽ | ഇഷ്ടമുള്ള എവിടെയും | ബസിന്റെ മുന്നിലൂടെ
answer: at the zebra lines
hint.en: Look for the black and white stripes.
hint.ml: കറുപ്പും വെളുപ്പും വരകൾ നോക്കൂ.
explain.en: Zebra lines are made for people to cross the road.
explain.ml: ആളുകൾക്ക് റോഡ് മുറിച്ചുകടക്കാനാണ് സീബ്രാ ലൈനുകൾ.
mistake anywhere we like: does not know zebra lines are for crossing

## ask
form: choice
en: What does a red signal light mean?
ml: ചുവന്ന സിഗ്നൽ ലൈറ്റ് എന്താണ് അർത്ഥമാക്കുന്നത്?
options: stop | go | get ready
options.ml: നിൽക്കുക | പോകാം | തയ്യാറാവുക
answer: stop
hint.en: Green means go. Red is the opposite.
hint.ml: പച്ച എന്നാൽ പോകാം. ചുവപ്പ് അതിന്റെ എതിര്.
explain.en: Red means stop.
explain.ml: ചുവപ്പ് എന്നാൽ നിൽക്കുക.
mistake go: mixed up red and green

## ask
form: choice
en: Without a footpath, which side of the road should we walk on?
ml: നടപ്പാത ഇല്ലെങ്കിൽ റോഡിന്റെ ഏത് വശത്തുകൂടി നടക്കണം?
options: the right side | the left side | the middle
options.ml: വലതുവശം | ഇടതുവശം | നടുവിൽ
answer: the right side
hint.en: Then you can see the vehicles coming towards you.
hint.ml: അപ്പോൾ നേരെ വരുന്ന വാഹനങ്ങൾ കാണാം.
explain.en: On the right side we can see vehicles coming towards us.
explain.ml: വലതുവശത്തുകൂടി നടന്നാൽ നേരെ വരുന്ന വാഹനങ്ങൾ കാണാം.
mistake the left side: does not know why the right side is safer

## ask
form: choice
en: When should we get down from a bus?
ml: ബസിൽ നിന്ന് എപ്പോഴാണ് ഇറങ്ങേണ്ടത്?
options: only after it stops | while it is moving | when it turns
options.ml: ബസ് നിന്നതിന് ശേഷം മാത്രം | ഓടിക്കൊണ്ടിരിക്കുമ്പോൾ | തിരിയുമ്പോൾ
answer: only after it stops
hint.en: Never jump from a moving vehicle.
hint.ml: ഓടുന്ന വാഹനത്തിൽ നിന്ന് ചാടരുത്.
explain.en: Get down only after the bus stops completely.
explain.ml: ബസ് പൂർണ്ണമായി നിന്നതിന് ശേഷം മാത്രം ഇറങ്ങുക.

## story
en: After school, Kuttan and his friends walked in a line on the right side of the road. At the junction the signal turned red, and all the cars stopped. The children looked right, then left, and crossed on the zebra lines. They climbed into the bus one by one and kept their hands inside all the way home.
ml: സ്കൂൾ വിട്ട ശേഷം കുട്ടനും കൂട്ടുകാരും റോഡിന്റെ വലതുവശത്തുകൂടി വരിയായി നടന്നു. കവലയിൽ സിഗ്നൽ ചുവപ്പായി, എല്ലാ കാറുകളും നിന്നു. കുട്ടികൾ വലത്തോട്ടും ഇടത്തോട്ടും നോക്കി സീബ്രാ ലൈനിലൂടെ കടന്നു. ഓരോരുത്തരായി ബസിൽ കയറി, വീടെത്തും വരെ കൈകൾ അകത്തുതന്നെ വെച്ചു.

## picture
visual: picture 🚸 🦓 🚦
en: Children crossing the road on zebra lines while the signal is red for cars.
ml: കാറുകൾക്ക് ചുവന്ന സിഗ്നൽ ഉള്ളപ്പോൾ സീബ്രാ ലൈനിലൂടെ റോഡ് കടക്കുന്ന കുട്ടികൾ.
