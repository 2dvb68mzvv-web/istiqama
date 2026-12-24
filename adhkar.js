/* Istiqama — adhkar du matin et du soir.
   Coran : texte Tanzil (Simple 1.0.2, tanzil.net, CC BY 3.0), copié tel quel. Invocations : Hisn al-Muslim,
   vérifiées mot à mot avec les sources des hadiths (sunnah.com). Traductions françaises indicatives,
   rédigées pour l'app. `only` : 'matin' ou 'soir' quand le dhikr est propre à un moment.
   `soir` : variante du texte pour le soir. `adds` : chaque répétition s'ajoute aussi au compteur du jour. */
'use strict';
window.ISTIQAMA_ADHKAR = [
  {
    id: 'kursi', title: 'Âyat al-Kursî', count: 1, ref: 'Coran 2:255 · Al-Hâkim 1/562',
    ar: 'أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ\nاللَّهُ لَا إِلَٰهَ إِلَّا هُوَ الْحَيُّ الْقَيُّومُ ۚ لَا تَأْخُذُهُ سِنَةٌ وَلَا نَوْمٌ ۚ لَهُ مَا فِي السَّمَاوَاتِ وَمَا فِي الْأَرْضِ ۗ مَنْ ذَا الَّذِي يَشْفَعُ عِنْدَهُ إِلَّا بِإِذْنِهِ ۚ يَعْلَمُ مَا بَيْنَ أَيْدِيهِمْ وَمَا خَلْفَهُمْ ۖ وَلَا يُحِيطُونَ بِشَيْءٍ مِنْ عِلْمِهِ إِلَّا بِمَا شَاءَ ۚ وَسِعَ كُرْسِيُّهُ السَّمَاوَاتِ وَالْأَرْضَ ۖ وَلَا يَئُودُهُ حِفْظُهُمَا ۚ وَهُوَ الْعَلِيُّ الْعَظِيمُ ﴿٢٥٥﴾',
    tr: 'A‘ûdhu billâhi mina-sh-shayṭâni-r-rajîm. Allâhu lâ ilâha illâ huwa-l-ḥayyu-l-qayyûm. Lâ ta’khudhuhu sinatun wa lâ nawm. Lahu mâ fi-s-samâwâti wa mâ fi-l-arḍ. Man dha-lladhî yashfa‘u ‘indahu illâ bi-idhnih. Ya‘lamu mâ bayna aydîhim wa mâ khalfahum, wa lâ yuḥîṭûna bi-shay’in min ‘ilmihi illâ bimâ shâ’. Wasi‘a kursiyyuhu-s-samâwâti wa-l-arḍ, wa lâ ya’ûduhu ḥifẓuhumâ, wa huwa-l-‘aliyyu-l-‘aẓîm.',
    fr: 'Je cherche la protection d’Allah contre Satan le maudit. Allah : il n’y a de divinité que Lui, le Vivant, Celui qui subsiste par Lui-même et fait subsister toute chose. Ni assoupissement ni sommeil ne L’atteignent. À Lui ce qui est dans les cieux et ce qui est sur la terre. Qui pourrait intercéder auprès de Lui sans Son autorisation ? Il sait ce qui les précède et ce qui les suit, et ils ne saisissent de Son savoir que ce qu’Il veut. Son Kursî s’étend sur les cieux et la terre, et les préserver ne Lui pèse pas. Il est le Très-Haut, l’Immense.'
  },
  {
    id: 'ikhlas', title: 'Sourate Al-Ikhlâs', count: 3, ref: 'Coran 112 · Abou Dawoud 5082 ; At-Tirmidhi 3575',
    ar: 'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ\nقُلْ هُوَ اللَّهُ أَحَدٌ ﴿١﴾ اللَّهُ الصَّمَدُ ﴿٢﴾ لَمْ يَلِدْ وَلَمْ يُولَدْ ﴿٣﴾ وَلَمْ يَكُنْ لَهُ كُفُوًا أَحَدٌ ﴿٤﴾',
    tr: 'Bismi-llâhi-r-raḥmâni-r-raḥîm. Qul huwa-llâhu aḥad. Allâhu-ṣ-ṣamad. Lam yalid wa lam yûlad. Wa lam yakun lahu kufuwan aḥad.',
    fr: 'Au nom d’Allah, le Tout Miséricordieux, le Très Miséricordieux. Dis : Il est Allah, Unique. Allah, l’Absolu, vers qui tout se tourne. Il n’a pas engendré et n’a pas été engendré, et nul n’est égal à Lui.'
  },
  {
    id: 'falaq', title: 'Sourate Al-Falaq', count: 3, ref: 'Coran 113 · Abou Dawoud 5082 ; At-Tirmidhi 3575',
    ar: 'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ\nقُلْ أَعُوذُ بِرَبِّ الْفَلَقِ ﴿١﴾ مِنْ شَرِّ مَا خَلَقَ ﴿٢﴾ وَمِنْ شَرِّ غَاسِقٍ إِذَا وَقَبَ ﴿٣﴾ وَمِنْ شَرِّ النَّفَّاثَاتِ فِي الْعُقَدِ ﴿٤﴾ وَمِنْ شَرِّ حَاسِدٍ إِذَا حَسَدَ ﴿٥﴾',
    tr: 'Bismi-llâhi-r-raḥmâni-r-raḥîm. Qul a‘ûdhu bi-rabbi-l-falaq. Min sharri mâ khalaq. Wa min sharri ghâsiqin idhâ waqab. Wa min sharri-n-naffâthâti fi-l-‘uqad. Wa min sharri ḥâsidin idhâ ḥasad.',
    fr: 'Au nom d’Allah, le Tout Miséricordieux, le Très Miséricordieux. Dis : je cherche la protection du Seigneur de l’aube naissante, contre le mal de ce qu’Il a créé, contre le mal de l’obscurité quand elle s’étend, contre le mal de celles qui soufflent sur les nœuds, et contre le mal de l’envieux quand il envie.'
  },
  {
    id: 'nas', title: 'Sourate An-Nâs', count: 3, ref: 'Coran 114 · Abou Dawoud 5082 ; At-Tirmidhi 3575',
    ar: 'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ\nقُلْ أَعُوذُ بِرَبِّ النَّاسِ ﴿١﴾ مَلِكِ النَّاسِ ﴿٢﴾ إِلَٰهِ النَّاسِ ﴿٣﴾ مِنْ شَرِّ الْوَسْوَاسِ الْخَنَّاسِ ﴿٤﴾ الَّذِي يُوَسْوِسُ فِي صُدُورِ النَّاسِ ﴿٥﴾ مِنَ الْجِنَّةِ وَالنَّاسِ ﴿٦﴾',
    tr: 'Bismi-llâhi-r-raḥmâni-r-raḥîm. Qul a‘ûdhu bi-rabbi-n-nâs. Maliki-n-nâs. Ilâhi-n-nâs. Min sharri-l-waswâsi-l-khannâs. Alladhî yuwaswisu fî ṣudûri-n-nâs. Mina-l-jinnati wa-n-nâs.',
    fr: 'Au nom d’Allah, le Tout Miséricordieux, le Très Miséricordieux. Dis : je cherche la protection du Seigneur des hommes, le Roi des hommes, le Dieu des hommes, contre le mal du tentateur qui se dérobe, qui souffle le mal dans les poitrines des hommes, qu’il soit des djinns ou des hommes.'
  },
  {
    id: 'mulk', title: 'Le matin, le royaume est à Allah', count: 1, ref: 'Muslim 2723',
    ar: 'أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ، وَالْحَمْدُ لِلَّهِ، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَٰذَا الْيَوْمِ وَخَيْرَ مَا بَعْدَهُ، وَأَعُوذُ بِكَ مِنْ شَرِّ مَا فِي هَٰذَا الْيَوْمِ وَشَرِّ مَا بَعْدَهُ، رَبِّ أَعُوذُ بِكَ مِنَ الْكَسَلِ وَسُوءِ الْكِبَرِ، رَبِّ أَعُوذُ بِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ',
    tr: 'Aṣbaḥnâ wa aṣbaḥa-l-mulku lillâh, wa-l-ḥamdu lillâh, lâ ilâha illa-llâhu waḥdahu lâ sharîka lah, lahu-l-mulku wa lahu-l-ḥamdu wa huwa ‘alâ kulli shay’in qadîr. Rabbi as’aluka khayra mâ fî hâdha-l-yawmi wa khayra mâ ba‘dah, wa a‘ûdhu bika min sharri mâ fî hâdha-l-yawmi wa sharri mâ ba‘dah. Rabbi a‘ûdhu bika mina-l-kasali wa sû’i-l-kibar. Rabbi a‘ûdhu bika min ‘adhâbin fi-n-nâri wa ‘adhâbin fi-l-qabr.',
    fr: 'Nous voici au matin, et le royaume appartient à Allah. Louange à Allah. Il n’y a de divinité qu’Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose. Seigneur, je Te demande le bien de ce jour et le bien de ce qui le suit, et je cherche Ta protection contre le mal de ce jour et le mal de ce qui le suit. Seigneur, je cherche Ta protection contre la paresse et les maux de la vieillesse. Seigneur, je cherche Ta protection contre un châtiment dans le Feu et un châtiment dans la tombe.',
    soir: {
      title: 'Le soir, le royaume est à Allah',
      ar: 'أَمْسَيْنَا وَأَمْسَى الْمُلْكُ لِلَّهِ، وَالْحَمْدُ لِلَّهِ، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَٰذِهِ اللَّيْلَةِ وَخَيْرَ مَا بَعْدَهَا، وَأَعُوذُ بِكَ مِنْ شَرِّ مَا فِي هَٰذِهِ اللَّيْلَةِ وَشَرِّ مَا بَعْدَهَا، رَبِّ أَعُوذُ بِكَ مِنَ الْكَسَلِ وَسُوءِ الْكِبَرِ، رَبِّ أَعُوذُ بِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ',
      tr: 'Amsaynâ wa amsa-l-mulku lillâh, wa-l-ḥamdu lillâh, lâ ilâha illa-llâhu waḥdahu lâ sharîka lah, lahu-l-mulku wa lahu-l-ḥamdu wa huwa ‘alâ kulli shay’in qadîr. Rabbi as’aluka khayra mâ fî hâdhihi-l-laylati wa khayra mâ ba‘dahâ, wa a‘ûdhu bika min sharri mâ fî hâdhihi-l-laylati wa sharri mâ ba‘dahâ. Rabbi a‘ûdhu bika mina-l-kasali wa sû’i-l-kibar. Rabbi a‘ûdhu bika min ‘adhâbin fi-n-nâri wa ‘adhâbin fi-l-qabr.',
      fr: 'Nous voici au soir, et le royaume appartient à Allah. Louange à Allah. Il n’y a de divinité qu’Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose. Seigneur, je Te demande le bien de cette nuit et le bien de ce qui la suit, et je cherche Ta protection contre le mal de cette nuit et le mal de ce qui la suit. Seigneur, je cherche Ta protection contre la paresse et les maux de la vieillesse. Seigneur, je cherche Ta protection contre un châtiment dans le Feu et un châtiment dans la tombe.'
    }
  },
  {
    id: 'bika', title: 'Par Toi nous vivons', count: 1, ref: 'At-Tirmidhi 3391',
    ar: 'اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ النُّشُورُ',
    tr: 'Allâhumma bika aṣbaḥnâ, wa bika amsaynâ, wa bika naḥyâ, wa bika namûtu, wa ilayka-n-nushûr.',
    fr: 'Ô Allah, c’est par Toi que nous atteignons le matin et par Toi que nous atteignons le soir, par Toi que nous vivons et par Toi que nous mourons, et c’est vers Toi la résurrection.',
    soir: {
      ar: 'اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ الْمَصِيرُ',
      tr: 'Allâhumma bika amsaynâ, wa bika aṣbaḥnâ, wa bika naḥyâ, wa bika namûtu, wa ilayka-l-maṣîr.',
      fr: 'Ô Allah, c’est par Toi que nous atteignons le soir et par Toi que nous atteignons le matin, par Toi que nous vivons et par Toi que nous mourons, et c’est vers Toi le retour.'
    }
  },
  {
    id: 'sayyid', title: 'Sayyid al-istighfâr', count: 1, ref: 'Al-Bukhari 6306',
    ar: 'اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَٰهَ إِلَّا أَنْتَ، خَلَقْتَنِي وَأَنَا عَبْدُكَ، وَأَنَا عَلَىٰ عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ، أَعُوذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ، أَبُوءُ لَكَ بِنِعْمَتِكَ عَلَيَّ، وَأَبُوءُ بِذَنْبِي فَاغْفِرْ لِي فَإِنَّهُ لَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ',
    tr: 'Allâhumma anta rabbî lâ ilâha illâ ant, khalaqtanî wa ana ‘abduk, wa ana ‘alâ ‘ahdika wa wa‘dika mâ-staṭa‘t, a‘ûdhu bika min sharri mâ ṣana‘t, abû’u laka bi-ni‘matika ‘alayya, wa abû’u bi-dhanbî, faghfir lî fa-innahu lâ yaghfiru-dh-dhunûba illâ ant.',
    fr: 'Ô Allah, Tu es mon Seigneur, il n’y a de divinité que Toi. Tu m’as créé et je suis Ton serviteur. Je reste fidèle à Ton pacte et à Ta promesse autant que je le peux. Je cherche Ta protection contre le mal de ce que j’ai fait. Je reconnais Tes bienfaits envers moi et je reconnais mon péché : pardonne-moi, car nul ne pardonne les péchés à part Toi.'
  },
  {
    id: 'bismillah', title: 'Au nom d’Allah, rien ne peut nuire', count: 3, ref: 'Abou Dawoud 5088 ; At-Tirmidhi 3388',
    ar: 'بِسْمِ اللَّهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْءٌ فِي الْأَرْضِ وَلَا فِي السَّمَاءِ وَهُوَ السَّمِيعُ الْعَلِيمُ',
    tr: 'Bismi-llâhi-lladhî lâ yaḍurru ma‘a-smihi shay’un fi-l-arḍi wa lâ fi-s-samâ’, wa huwa-s-samî‘u-l-‘alîm.',
    fr: 'Au nom d’Allah, avec le nom de qui rien ne peut nuire, ni sur la terre ni dans le ciel. Il est Celui qui entend tout, Celui qui sait tout.'
  },
  {
    id: 'radi', title: 'J’agrée Allah comme Seigneur', count: 3, ref: 'At-Tirmidhi 3389 ; Ahmad 18967',
    ar: 'رَضِيتُ بِاللَّهِ رَبًّا، وَبِالْإِسْلَامِ دِينًا، وَبِمُحَمَّدٍ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ نَبِيًّا',
    tr: 'Raḍîtu bi-llâhi rabbâ, wa bi-l-islâmi dînâ, wa bi-Muḥammadin ṣalla-llâhu ‘alayhi wa sallama nabiyyâ.',
    fr: 'J’agrée Allah comme Seigneur, l’islam comme religion et Muhammad ﷺ comme Prophète.'
  },
  {
    id: 'afini', title: 'Demande de santé', count: 3, ref: 'Abou Dawoud 5090',
    ar: 'اللَّهُمَّ عَافِنِي فِي بَدَنِي، اللَّهُمَّ عَافِنِي فِي سَمْعِي، اللَّهُمَّ عَافِنِي فِي بَصَرِي، لَا إِلَٰهَ إِلَّا أَنْتَ. اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْكُفْرِ وَالْفَقْرِ، اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ عَذَابِ الْقَبْرِ، لَا إِلَٰهَ إِلَّا أَنْتَ',
    tr: 'Allâhumma ‘âfinî fî badanî, Allâhumma ‘âfinî fî sam‘î, Allâhumma ‘âfinî fî baṣarî, lâ ilâha illâ ant. Allâhumma innî a‘ûdhu bika mina-l-kufri wa-l-faqr, Allâhumma innî a‘ûdhu bika min ‘adhâbi-l-qabr, lâ ilâha illâ ant.',
    fr: 'Ô Allah, accorde-moi la santé dans mon corps, dans mon ouïe et dans ma vue. Il n’y a de divinité que Toi. Ô Allah, je cherche Ta protection contre la mécréance et la pauvreté. Ô Allah, je cherche Ta protection contre le châtiment de la tombe. Il n’y a de divinité que Toi.'
  },
  {
    id: 'hasbi', title: 'Allah me suffit', count: 7, ref: 'Abou Dawoud 5081 ; Ibn as-Sunnî 71',
    ar: 'حَسْبِيَ اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ عَلَيْهِ تَوَكَّلْتُ وَهُوَ رَبُّ الْعَرْشِ الْعَظِيمِ',
    tr: 'Ḥasbiya-llâhu lâ ilâha illâ huwa, ‘alayhi tawakkaltu wa huwa rabbu-l-‘arshi-l-‘aẓîm.',
    fr: 'Allah me suffit, il n’y a de divinité que Lui. C’est en Lui que je place ma confiance, et Il est le Seigneur du Trône immense.'
  },
  {
    id: 'hayy', title: 'Ô Vivant, ô Subsistant', count: 1, ref: 'Al-Hâkim 1/545',
    ar: 'يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ، أَصْلِحْ لِي شَأْنِيَ كُلَّهُ، وَلَا تَكِلْنِي إِلَىٰ نَفْسِي طَرْفَةَ عَيْنٍ',
    tr: 'Yâ ḥayyu yâ qayyûm, bi-raḥmatika astaghîth, aṣliḥ lî sha’niya kullah, wa lâ takilnî ilâ nafsî ṭarfata ‘ayn.',
    fr: 'Ô Vivant, ô Celui qui subsiste par Lui-même, c’est Ta miséricorde que j’implore : améliore toutes mes affaires et ne me laisse pas à moi-même, ne serait-ce que le temps d’un clin d’œil.'
  },
  {
    id: 'kalimat', title: 'Les paroles parfaites d’Allah', count: 3, ref: 'Muslim 2709 ; Ahmad 7898', only: 'soir',
    ar: 'أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ',
    tr: 'A‘ûdhu bi-kalimâti-llâhi-t-tâmmâti min sharri mâ khalaq.',
    fr: 'Je cherche protection par les paroles parfaites d’Allah contre le mal de ce qu’Il a créé.'
  },
  {
    id: 'tahlil', title: 'Il n’y a de divinité qu’Allah', count: 10, ref: 'Al-Bukhari 6404 ; Muslim 2693',
    ar: 'لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ',
    tr: 'Lâ ilâha illa-llâhu waḥdahu lâ sharîka lah, lahu-l-mulku wa lahu-l-ḥamd, wa huwa ‘alâ kulli shay’in qadîr.',
    fr: 'Il n’y a de divinité qu’Allah, Seul, sans associé. À Lui la royauté et la louange, et Il est capable de toute chose.',
    adds: 'dhikr'
  },
  {
    id: 'subhan', title: 'Gloire et louange à Allah', count: 100, ref: 'Muslim 2692',
    ar: 'سُبْحَانَ اللَّهِ وَبِحَمْدِهِ',
    tr: 'Subḥâna-llâhi wa bi-ḥamdih.',
    fr: 'Gloire et louange à Allah.',
    adds: 'dhikr'
  },
  {
    id: 'istighfar', title: 'Demander pardon', count: 100, ref: 'Al-Bukhari 6307 ; Muslim 2702', only: 'matin',
    ar: 'أَسْتَغْفِرُ اللَّهَ وَأَتُوبُ إِلَيْهِ',
    tr: 'Astaghfiru-llâha wa atûbu ilayh.',
    fr: 'Je demande pardon à Allah et je me repens à Lui.',
    adds: 'istighfar'
  },
  {
    id: 'salat', title: 'Prière sur le Prophète ﷺ', count: 10, ref: 'At-Tabarânî (Sahîh at-Targhîb 656)',
    ar: 'اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَىٰ نَبِيِّنَا مُحَمَّدٍ',
    tr: 'Allâhumma ṣalli wa sallim ‘alâ nabiyyinâ Muḥammad.',
    fr: 'Ô Allah, prie sur notre Prophète Muhammad et accorde-lui la paix.',
    adds: 'dhikr'
  }
];
