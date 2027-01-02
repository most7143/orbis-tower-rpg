> 최신 기준: 2026-12-08 · 상태: 참고 자료 — 원본 스킬 그림 노드와 MSW RUID 목록

# 원본 스킬 그림 노드 목록 (A단계)

자동 생성: `tools/build_res.py`. 기계용 목록은 `resources.json`.

- 상태: **있음** = 쓸 수 있는 MSW RUID 있음 / **업로드 필요** = MSW에 없음 / **업로드 필요(팩 프레임 수 다름)** = MSW 팩은 예전 판이라 프레임 수가 최신 원본과 다름 / **보류** = 전투 연출이 아닌 UI 숫자
- 출처: `A단계 업로드` (이번 단계에서 최신 원본으로 올림), `V2 업로드` (스킬 V2 때 최신 원본으로 올림), `SkillFxTable` (지금 표에서 쓰는 클립), `MSW팩` (MSW 저장소의 `skill/<img>/skill/<id>` 팩), `JobSkillTable.IconRUID`
- 사용처: 그 RUID가 프로젝트 csv·mlua 어디에 이미 들어 있는지

## 합계

- 있음: 854
- 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀): 81
- 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님): 19

## Hero

| 스킬 | 원본 | 노드 | 프레임 | 합계ms | 최대 크기 | 상태 | RUID | 출처 | 사용처 |
|---|---|---|---|---|---|---|---|---|---|
| H01 슬래시 블러스트 | 1001005 | `icon` | 1 | 0 | 32×32 | 있음 | a5416a5f21aa4a71b39d54a6a5179d14 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H01 슬래시 블러스트 | 1001005 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 3c9bcefb5e6941adb3e3dfd342639164 | MSW팩 |  |
| H01 슬래시 블러스트 | 1001005 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 483eb8ee3c4a462191717e5ae7cf4876 | MSW팩 |  |
| H01 슬래시 블러스트 | 1001005 | `effect` | 11 | 660 | 444×224 | 있음 | ce2452fe680d4036b9966472cd60da48 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H01 슬래시 블러스트 | 1001005 | `hit/0` | 6 | 360 | 148×152 | 있음 | a0c06e4e3cd64be38b1a6c21a1b71290 | V2 업로드(최신 원본) | SkillActionTable.csv |
| H02 브랜디쉬 | 1101011 | `icon` | 1 | 0 | 32×32 | 있음 | 57886d87b5f54025be7639875f373653 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H02 브랜디쉬 | 1101011 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | f01f2a399af5468cabccba2eb25ed523 | MSW팩 |  |
| H02 브랜디쉬 | 1101011 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 42f273aedaa347d19b9f77b475ba25af | MSW팩 |  |
| H02 브랜디쉬 | 1101011 | `effect` | 11(+빈 1) | 780 | 416×240 | 있음 | e462025d37db4429a279df45903dedb3 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H02 브랜디쉬 | 1101011 | `hit/0` | 8 | 480 | 176×136 | 있음 | 823ef598083443869a1829e68ffa1450 | V2 업로드(최신 원본) | SkillActionTable.csv |
| H02 브랜디쉬 | 1101011 | `hit/1` | 8 | 480 | 124×212 | 있음 | 5603719c064541c497b80a9df13e98eb | V2 업로드(최신 원본) | SkillActionTable.csv |
| H03 패닉 | 1111003 | `icon` | 1 | 0 | 32×32 | 있음 | 8d71243d59684151b349cb3583a6c46a | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| H03 패닉 | 1111003 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 2da2718ad537458abfbf99d130c9149f | MSW팩 |  |
| H03 패닉 | 1111003 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | eb37ab9548c44b329017a5035c149c6e | MSW팩 |  |
| H03 패닉 | 1111003 | `effect` | 21 | 1890 | 516×436 | 있음 | daa8638e9fcf47979c78001c84232bd7 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H03 패닉 | 1111003 | `mob` | 8 | 720 | 148×148 | 있음 | 009c13421b474ba08094d6171994fd25 | V2 업로드(최신 원본) | HeroCombat.mlua |
| H04 코마 | 1111003 | `icon` | 1 | 0 | 32×32 | 있음 · 중복 | 38a6aefef6784c42967a997795dba30f | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| H04 코마 | 1111003 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 · 중복 | 2da2718ad537458abfbf99d130c9149f | MSW팩 |  |
| H04 코마 | 1111003 | `iconDisabled` | 1 | 0 | 32×32 | 있음 · 중복 | eb37ab9548c44b329017a5035c149c6e | MSW팩 |  |
| H04 코마 | 1111003 | `effect` | 21 | 1890 | 516×436 | 있음 · 중복 | daa8638e9fcf47979c78001c84232bd7 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H04 코마 | 1111003 | `mob` | 8 | 720 | 148×148 | 있음 · 중복 | 009c13421b474ba08094d6171994fd25 | V2 업로드(최신 원본) | HeroCombat.mlua |
| H05 인레이지 | 1120010 | `icon` | 1 | 0 | 32×32 | 있음 | 14c64ff02eb64da0be624eed933e9d9c | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| H05 인레이지 | 1120010 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| H05 인레이지 | 1120010 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| H05 인레이지 | 1120010 | `effect` | 18 | 1080 | 488×448 | 있음 | 1b50cb9a3e3b47548b0940abd9cc2a9d | A단계 업로드(최신 원본) |  |
| H06 인사이징 | 1121015 | `icon` | 1 | 0 | 32×32 | 있음 | d6c209d785f04116a357aacc450b0ebf | JobSkillTable.IconRUID | JobSkillTable.csv |
| H06 인사이징 | 1121015 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | f3d5426ad86b40c6bc134753d3939145 | MSW팩 |  |
| H06 인사이징 | 1121015 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | d844bae22fbb44d7a0090c94ce97d9a8 | MSW팩 |  |
| H06 인사이징 | 1121015 | `effect` | 16 | 1440 | 280×320 | 있음 | 9c3e98826bde4515926bd4142be4af99 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H06 인사이징 | 1121015 | `effect0` | 22 | 1980 | 1056×844 | 있음 | ae6e8359357d485287e8446c1dff4dab | V2 업로드(최신 원본) | SkillFxTable.csv |
| H06 인사이징 | 1121015 | `hit/0` | 9 | 810 | 216×196 | 있음 | 50f5d0c7d28b4a0196b8d140e5cefb56 | V2 업로드(최신 원본) | SkillActionTable.csv |
| H07 오라 블레이드 | 1111016 | `icon` | 1 | 0 | 32×32 | 있음 | 483690e55c974444aef84df3a6331d93 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| H07 오라 블레이드 | 1111016 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 51325723e3c64e98b8f9a641fa084d3c | MSW팩 |  |
| H07 오라 블레이드 | 1111016 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 1cb90916046048e98d0968f7517a2351 | MSW팩 |  |
| H07 오라 블레이드 | 1111016 | `effect` | 15 | 900 | 556×488 | 있음 | 65986051a76f4f4fbd56cc0b9c9ea20e | V2 업로드(최신 원본) | SkillFxTable.csv |
| H07 오라 블레이드 | 1111016 | `hit/0` | 12 | 720 | 208×212 | 있음 | e9bb81f0eb9f45efa3b808e3a8fe03bc | V2 업로드(최신 원본) | SkillActionTable.csv |
| H07 오라 블레이드 | 1111016 | `shootobj/layerList/b1` | 6 | 360 | 492×356 | 있음 | 2a128f46b0c54f4d8bfafdd2fb29f568 | MSW팩 | HeroCombat.mlua |
| H08 레이징 블로우 | 1121008 | `icon` | 1 | 0 | 32×32 | 있음 | 311da47ba7084f46a18a7d73730dc381 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H08 레이징 블로우 | 1121008 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 2987491f5bfe4fd196945f888ef35c4d | MSW팩 |  |
| H08 레이징 블로우 | 1121008 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 716beb69f05a4282a352b4b7239e93c0 | MSW팩 |  |
| H08 레이징 블로우 | 1121008 | `effect` | 18 | 930 | 760×440 | 있음 | ea354f925e2a42638dfc848a2ccfe343 | SkillFxTable | SkillFxTable.csv |
| H08 레이징 블로우 | 1121008 | `hit/0` | 6 | 360 | 184×176 | 있음 | d8177df4e2974b4b9936cb19afe0543f | A단계 업로드(최신 원본) |  |
| H09 레이지 업라이징 | 1121052 | `icon` | 1 | 0 | 32×32 | 있음 | f73aaa1f54454b0c9fe2df25dedfcc99 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H09 레이지 업라이징 | 1121052 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 85501fc76b364b2c8e44eed498349b01 | MSW팩 |  |
| H09 레이지 업라이징 | 1121052 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 5fd52775c0c04e0f89c27ea86b5ae602 | MSW팩 |  |
| H09 레이지 업라이징 | 1121052 | `effect` | 18 | 1620 | 316×312 | 있음 | 65bdb2bd7db94c10a48260ca707cd514 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H09 레이지 업라이징 | 1121052 | `effect0` | 21(+빈 1) | 2250 | 1260×844 | 있음 | 13e885d5284649bebedb3ebc4a300e35 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H09 레이지 업라이징 | 1121052 | `effect1` | 17(+빈 1) | 2340 | 1020×592 | 있음 | de2fbb7f0eed4e468569de62cab4fe87 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H09 레이지 업라이징 | 1121052 | `hit/0` | 8 | 720 | 308×248 | 있음 | be7c1fa228be45f780c540c7e8f3257a | V2 업로드(최신 원본) | SkillActionTable.csv |
| H10 발할라 | 1121054 | `icon` | 1 | 0 | 32×32 | 있음 | 8e52272073fa4f8f9229bf6f05af76a3 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H10 발할라 | 1121054 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 5e5a25fea92141b8b0e3cf23dfbcbeb1 | MSW팩 |  |
| H10 발할라 | 1121054 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 107a5105f4404c57bdb92a7778dadfb4 | MSW팩 |  |
| H10 발할라 | 1121054 | `effect` | 8 | 720 | 552×228 | 있음 | 2af9e28234f842ac8887b44d705b0079 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H10 발할라 | 1121054 | `effect0` | 16 | 1440 | 540×500 | 있음 | f7c2097087bd427885eec9a3caad97a3 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H10 발할라 | 1121054 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| H11 에픽 어드벤쳐 | 1121053 | `icon` | 1 | 0 | 32×32 | 있음 | 2d489bb379454100b32f50c2c5b5f698 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| H11 에픽 어드벤쳐 | 1121053 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 3348fd3fbcab47df86066168ac48b1d7 | MSW팩 |  |
| H11 에픽 어드벤쳐 | 1121053 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 7e765d7d7e3f4bdda10c715f019c8f55 | MSW팩 |  |
| H11 에픽 어드벤쳐 | 1121053 | `effect` | 17(+빈 1) | 1320 | 416×396 | 있음 | d5fe419a25f648b5a77c2b9a65b6910a | A단계 업로드(최신 원본) |  |
| H11 에픽 어드벤쳐 | 1121053 | `effect0` | 22 | 1320 | 664×492 | 있음 | cf4cb8d28b7e433184793c8187faf661 | MSW팩 | SkillActionTable.csv |
| H12 소드 오브 버닝 소울 | 400011001 | `icon` | 1 | 0 | 32×32 | 있음 | f97f557e480f482db24679f0d53e6e30 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| H12 소드 오브 버닝 소울 | 400011001 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 9cb87e09570f42a2a0c64acf6450c6a6 | MSW팩 |  |
| H12 소드 오브 버닝 소울 | 400011001 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 5472597ef76e488ebd7aeb1038650d84 | MSW팩 |  |
| H12 소드 오브 버닝 소울 | 400011001 | `summon/summoned` | 11 | 990 | 316×340 | 있음 | cb8d8eb3c0a342179c73d606951b4331 | MSW팩 | HeroCombat.mlua,SkillActionTable.csv |
| H12 소드 오브 버닝 소울 | 400011001 | `summon/move` | 8 | 960 | 120×268 | 있음 | 67c4d662f89d4f19a4d8f27bf2e47a45 | MSW팩 |  |
| H12 소드 오브 버닝 소울 | 400011001 | `summon/attack1` | 8 | 420 | 652×292 | 있음 | 559c09b3b2ed40f4a4a6c82d927e88f7 | A단계 업로드(최신 원본) |  |
| H12 소드 오브 버닝 소울 | 400011001 | `summon/attack1/info/hit` | 6 | 360 | 252×240 | 있음 | d750662cf8424955928240748813605e | MSW팩 | HeroCombat.mlua |
| H12 소드 오브 버닝 소울 | 400011001 | `summon/die` | 8 | 960 | 124×268 | 있음 | e27c66de556843fd826184d0ddc9da18 | MSW팩 | HeroCombat.mlua |
| H12 소드 오브 버닝 소울 | 400011001 | `summon/stand` | 8 | 960 | 120×268 | 있음 | 9180909395934b4ab2dfb47f87864813 | MSW팩 | HeroCombat.mlua |
| H13 콤보 데스폴트 | 400011027 | `icon` | 1 | 0 | 32×32 | 있음 | 79008d4a85ca4b42bc0b798b7a91bfd6 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H13 콤보 데스폴트 | 400011027 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | d6b9e33d4bdd4135a096a5240b4ce2e9 | MSW팩 |  |
| H13 콤보 데스폴트 | 400011027 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 04f76519c9b34e2f8160d73a47fdec36 | MSW팩 |  |
| H13 콤보 데스폴트 | 400011027 | `screen` | 48(+빈 21) | 2880 | 684×384 | 있음 | 9aac6392c97e4b7f96899d3b02de1cf9 | MSW팩 | HeroCombat.mlua |
| H13 콤보 데스폴트 | 400011027 | `effect` | 24 | 1440 | 1152×444 | 있음 | bd80e5dd22f347a3b83b0593af088d8b | V2 업로드(최신 원본) | SkillFxTable.csv |
| H13 콤보 데스폴트 | 400011027 | `hit/0` | 6 | 540 | 304×248 | 있음 | 8fbc190b16c241878cbaebf1f91e9d0a | V2 업로드(최신 원본) | SkillActionTable.csv |
| H13 콤보 데스폴트 | 400011027 | `special/0` | 19 | 0 | 192×140 | 있음 | 77462e69be8b48ee96180b6436a4f548 | MSW팩 |  |
| H13 콤보 데스폴트 | 400011027 | `special/1` | 19 | 0 | 304×220 | 있음 | eea2edf1949a44459ae5aa0a8ab144ac | MSW팩 |  |
| H13 콤보 데스폴트 | 400011027 | `special/2` | 20 | 0 | 432×320 | 있음 | c70231d7d93440479e77cee4f7bf0a6d | MSW팩 |  |
| H13 콤보 데스폴트 | 400011027 | `special/3` | 20 | 0 | 524×440 | 있음 | f23ddda26900431498e42c883d8f7635 | MSW팩 |  |
| H14 소드 일루전 | 400011124 | `icon` | 1 | 0 | 32×32 | 있음 | 265d602760164528a4418be4d7e4d39b | JobSkillTable.IconRUID | JobSkillTable.csv |
| H14 소드 일루전 | 400011124 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 440a81e60c9d451199fc1189ad5df270 | MSW팩 |  |
| H14 소드 일루전 | 400011124 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | b0d0d33794cc4721bde3c746f6969568 | MSW팩 |  |
| H14 소드 일루전 | 400011124 | `effect0` | 54(+빈 1) | 2760 | 740×492 | 있음 | 18bd4601369c4bb6bbe07da72c31d1d0 | A단계 업로드(최신 원본) |  |
| H14 소드 일루전 | 400011124 | `effect` | 23 | 1290 | 1060×560 | 있음 | 3167048c17b94a809f83836a1dfc4575 | MSW팩 | SkillActionTable.csv |
| H15 콤보 인스팅트 | 400011073 | `icon` | 1 | 0 | 32×32 | 있음 | 941c7381b20d4a92896f34da0a56fe18 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| H15 콤보 인스팅트 | 400011073 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 093dec1b327b4c03a98e69ef8cbb07fa | MSW팩 |  |
| H15 콤보 인스팅트 | 400011073 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 35964c666888432fa1d52ddfd42ee2c3 | MSW팩 |  |
| H15 콤보 인스팅트 | 400011073 | `effect` | 12 | 1080 | 368×340 | 있음 | 9614059b678a48eea2b6ee34a6e81a5b | MSW팩 |  |
| H20 플래시 슬래시 | 1101014 | `icon` | 1 | 0 | 32×32 | 있음 | ae37b378953b43949791e605d0e3860e | JobSkillTable.IconRUID | JobSkillTable.csv |
| H20 플래시 슬래시 | 1101014 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | d5eee8bab3664b15814c75a8c6807b72 | MSW팩 |  |
| H20 플래시 슬래시 | 1101014 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 0957866df1e84f46bbe2ec8c5d20fe53 | MSW팩 |  |
| H20 플래시 슬래시 | 1101014 | `special` | 7(+빈 1) | 600 | 472×160 | 있음 | 7bc3041a25934c14a2c6e4a78420bc89 | MSW팩 |  |
| H20 플래시 슬래시 | 1101014 | `effect` | 9(+빈 1) | 300 | 780×268 | 있음 | 9df732d9e4cf477297f5501b6a07132f | MSW팩 |  |
| H20 플래시 슬래시 | 1101014 | `hit/0` | 6 | 360 | 300×188 | 있음 | 9c968d7e53ba4ccc8b242ac6d5748e40 | MSW팩 |  |
| H20 플래시 슬래시 | 1101014 | `number*/*` | 15 | 0 | 11×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| H21 브레이브 슬래시 | 1111010 | `icon` | 1 | 0 | 32×32 | 있음 | b30bc846136a42ecbb6349f1e21f73da | JobSkillTable.IconRUID | JobSkillTable.csv |
| H21 브레이브 슬래시 | 1111010 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 880efe8e26bd41c18e08e8813463977c | MSW팩 |  |
| H21 브레이브 슬래시 | 1111010 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | a5af273d81b446be9a01a6b3974db5d6 | MSW팩 |  |
| H21 브레이브 슬래시 | 1111010 | `effect` | 13(+빈 1) | 780 | 668×480 | 있음 | d3e783cc2af940bf94af0954a822e1b4 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H21 브레이브 슬래시 | 1111010 | `effect0` | 13(+빈 1) | 840 | 448×360 | 있음 | ab5fc587565b496999981f54e4451e7f | V2 업로드(최신 원본) | SkillFxTable.csv |
| H21 브레이브 슬래시 | 1111010 | `hit/0` | 7 | 420 | 264×220 | 있음 | 85d90bc45bd94367b16928ca9fdbe376 | V2 업로드(최신 원본) | SkillActionTable.csv |
| H22 스카링 소드 | 1111003 | `icon` | 1 | 0 | 32×32 | 있음 · 중복 | 83459bbc508241f4ac0e8e92b6e75aa4 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H22 스카링 소드 | 1111003 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 · 중복 | 2da2718ad537458abfbf99d130c9149f | MSW팩 |  |
| H22 스카링 소드 | 1111003 | `iconDisabled` | 1 | 0 | 32×32 | 있음 · 중복 | eb37ab9548c44b329017a5035c149c6e | MSW팩 |  |
| H22 스카링 소드 | 1111003 | `effect` | 21 | 1890 | 516×436 | 있음 · 중복 | daa8638e9fcf47979c78001c84232bd7 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H22 스카링 소드 | 1111003 | `mob` | 8 | 720 | 148×148 | 있음 · 중복 | 009c13421b474ba08094d6171994fd25 | V2 업로드(최신 원본) | HeroCombat.mlua |
| H23 레이징 블로우 VI | 1141000 | `icon` | 1 | 0 | 32×32 | 있음 | 7c18c0382eb84240b88266afe3350e01 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H23 레이징 블로우 VI | 1141000 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 7a962bf9041d494d95701e968dce722a | MSW팩 |  |
| H23 레이징 블로우 VI | 1141000 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 63f9a795d49141cda0dbe9885c5e076b | MSW팩 |  |
| H23 레이징 블로우 VI | 1141000 | `effect` | 17 | 930 | 860×532 | 있음 | 8e3ac5b0e7ea4919bd8dc48d7c44748f | MSW팩 |  |
| H23 레이징 블로우 VI | 1141000 | `hit/0` | 6 | 360 | 176×176 | 있음 | 247e76427403408292103c69ad3fb722 | MSW팩 |  |
| H24 인사이징 VI | 1141008 | `icon` | 1 | 0 | 32×32 | 있음 | 31c2c44034f44f298e0477523d935218 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H24 인사이징 VI | 1141008 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| H24 인사이징 VI | 1141008 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| H24 인사이징 VI | 1141008 | `effect` | 22 | 1320 | 1372×1084 | 있음 | 765f4cbc7a4a4c589f8c354aab01b233 | A단계 업로드(최신 원본) |  |
| H24 인사이징 VI | 1141008 | `effect0` | 14 | 840 | 484×344 | 있음 | 078885ed35224a129cf71d8e12771b24 | A단계 업로드(최신 원본) |  |
| H24 인사이징 VI | 1141008 | `hit/0` | 8 | 480 | 204×200 | 있음 | 56e6936125784e199d1961dc8b587d09 | A단계 업로드(최신 원본) |  |
| H25 레이지 업라이징 VI | 1141002 | `icon` | 1 | 0 | 32×32 | 있음 | 1cd5c34391ff45348f4200b02fa9a236 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H25 레이지 업라이징 VI | 1141002 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | da64af3ebb9f46359cf220aa163dc66e | MSW팩 |  |
| H25 레이지 업라이징 VI | 1141002 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 76b7c668ed364f5a9e56fcd79b38e090 | MSW팩 |  |
| H25 레이지 업라이징 VI | 1141002 | `effect` | 13 | 780 | 308×304 | 있음 | 1f1b905f8ef240f3bb3d37c99cd8c071 | MSW팩 |  |
| H25 레이지 업라이징 VI | 1141002 | `effect0` | 25(+빈 1) | 1500 | 1260×920 | 있음 | 081ddd2f745e4418b6b9f022b4fecbf1 | MSW팩 |  |
| H25 레이지 업라이징 VI | 1141002 | `effect1` | 17(+빈 1) | 1440 | 1012×632 | 있음 | f0bd35068a21402da67580701367d894 | MSW팩 |  |
| H25 레이지 업라이징 VI | 1141002 | `hit/0` | 8 | 480 | 244×200 | 있음 | 854ff20f88bc47b897ea310988fdc8cf | MSW팩 |  |
| H26 발할라 VI | 1141006 | `icon` | 1 | 0 | 32×32 | 있음 | fd84e2ad6474470da79603470fd896be | JobSkillTable.IconRUID | JobSkillTable.csv |
| H26 발할라 VI | 1141006 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| H26 발할라 VI | 1141006 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| H26 발할라 VI | 1141006 | `effect` | 13(+빈 1) | 1380 | 604×692 | 있음 | d79d327fdfdd452baebf9d009697f38f | A단계 업로드(최신 원본) |  |
| H26 발할라 VI | 1141006 | `effect0` | 23 | 1380 | 768×672 | 있음 | ef66718011b44b03ba0d689f02fe8aec | A단계 업로드(최신 원본) |  |
| H26 발할라 VI | 1141006 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| H27 스피릿 칼리버 | 1141500 | `icon` | 1 | 0 | 32×32 | 있음 | c440d6f7f68d46be80f4182b17c08c6d | JobSkillTable.IconRUID | JobSkillTable.csv |
| H27 스피릿 칼리버 | 1141500 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | f90c1440bd844e51b11bf4d167914e9a | MSW팩 |  |
| H27 스피릿 칼리버 | 1141500 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | f357e8dcae564987aa6d63363afeae44 | MSW팩 |  |
| H27 스피릿 칼리버 | 1141500 | `hit/0` | 11 | 660 | 224×212 | 있음 | e9d31f44820945dda2be6538ed20742b | MSW팩 |  |
| H30 스피릿 블레이드 | 1101006 | `icon` | 1 | 0 | 32×32 | 있음 | eacc4e8298614af7bba0661885376ba5 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H30 스피릿 블레이드 | 1101006 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | f157a4f40bb348d4a96fe9e70c3720ac | MSW팩 |  |
| H30 스피릿 블레이드 | 1101006 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 2bdcceee016643e780009d43037db82b | MSW팩 |  |
| H30 스피릿 블레이드 | 1101006 | `effect` | 17 | 1020 | 324×432 | 있음 | 0366b374b24147e5bfc9881f24dab0c5 | V2 업로드(최신 원본) | SkillFxTable.csv |
| H30 스피릿 블레이드 | 1101006 | `affected` | 9 | 540 | 144×248 | 있음 | d960b518dd634c5f9c8dc0183f7ad7a6 | V2 업로드(최신 원본) | HeroCombat.mlua |
| H31 파이널 어택 | 1100002 | `icon` | 1 | 0 | 32×32 | 있음 | 87c867d67c51474ea31f8c441425e2ab | JobSkillTable.IconRUID | JobSkillTable.csv |
| H31 파이널 어택 | 1100002 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 3baf00084d4f4e36b2e41413ce9f53c6 | MSW팩 |  |
| H31 파이널 어택 | 1100002 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | da3f18c8af1c43ccbf937b9ff86c1bc1 | MSW팩 |  |
| H31 파이널 어택 | 1100002 | `hit/0` | 5 | 300 | 132×140 | 있음 | ea8937495a8746c3bb0dd94e4307177b | V2 업로드(최신 원본) | HeroCombat.mlua |
| H32 어드밴스드 파이널 어택 | 1120013 | `icon` | 1 | 0 | 32×32 | 있음 | 1f475cdd84c3484f8209de529b178da4 | JobSkillTable.IconRUID | JobSkillTable.csv |
| H32 어드밴스드 파이널 어택 | 1120013 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 37141902b0ec42d69bac46136f1c3d52 | MSW팩 |  |
| H32 어드밴스드 파이널 어택 | 1120013 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 82ffbe6034cc465ab346dccb0cec849a | MSW팩 |  |
| H32 어드밴스드 파이널 어택 | 1120013 | `hit/0` | 6 | 360 | 192×176 | 있음 | 7e50e9e144dd4d7eaa0413111a2f10fe | V2 업로드(최신 원본) | HeroCombat.mlua |
| H33 콤보 인스팅트 | 400011073 | `icon` | 1 | 0 | 32×32 | 있음 · 중복 | 941c7381b20d4a92896f34da0a56fe18 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| H33 콤보 인스팅트 | 400011073 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 · 중복 | 093dec1b327b4c03a98e69ef8cbb07fa | MSW팩 |  |
| H33 콤보 인스팅트 | 400011073 | `iconDisabled` | 1 | 0 | 32×32 | 있음 · 중복 | 35964c666888432fa1d52ddfd42ee2c3 | MSW팩 |  |
| H33 콤보 인스팅트 | 400011073 | `effect` | 12 | 1080 | 368×340 | 있음 · 중복 | 9614059b678a48eea2b6ee34a6e81a5b | MSW팩 |  |

## Bishop

| 스킬 | 원본 | 노드 | 프레임 | 합계ms | 최대 크기 | 상태 | RUID | 출처 | 사용처 |
|---|---|---|---|---|---|---|---|---|---|
| B01 에너지 볼트 | 2001008 | `icon` | 1 | 0 | 32×32 | 있음 | e153e514bd3d413a9bd66200ce4ce4b6 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B01 에너지 볼트 | 2001008 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | e84880eaf89442128d3af2be5c80a74f | MSW팩 |  |
| B01 에너지 볼트 | 2001008 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 094832327bd64cd5898aa09af066e1d3 | MSW팩 |  |
| B01 에너지 볼트 | 2001008 | `effect` | 16 | 960 | 232×220 | 있음 | 6bab31b30e644d89be245c48426f1f92 | V2 업로드(최신 원본) | SkillFxTable.csv |
| B01 에너지 볼트 | 2001008 | `ball` | 10 | 900 | 164×164 | 있음 | ff93947729ff4b7c8f90c01ce5b140e6 | A단계 업로드(최신 원본) |  |
| B01 에너지 볼트 | 2001008 | `special` | 11 | 990 | 360×360 | 있음 | 763fa00d0d104661b8caed7be28cfc4c | A단계 업로드(최신 원본) |  |
| B01 에너지 볼트 | 2001008 | `hit/0` | 8 | 720 | 140×140 | 있음 | cf110cd4c60942bcbedcda2db958b58d | V2 업로드(최신 원본) | SkillActionTable.csv |
| B02 홀리 애로우 | 2301005 | `icon` | 1 | 0 | 32×32 | 있음 | 36a3a4e36cc84cbf8ef42cbe3b5a6a1f | JobSkillTable.IconRUID | JobSkillTable.csv |
| B02 홀리 애로우 | 2301005 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | e19a0949828642c6bde6f21d6f1cbe7a | MSW팩 |  |
| B02 홀리 애로우 | 2301005 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 4aa47e9801974cdea6657fe815f4269a | MSW팩 |  |
| B02 홀리 애로우 | 2301005 | `effect` | 18 | 1080 | 608×292 | 있음 | 788043eb8a3345698ce28b981f3ff268 | V2 업로드(최신 원본) | SkillFxTable.csv |
| B02 홀리 애로우 | 2301005 | `hit/0` | 8 | 480 | 164×164 | 있음 | 9bd3dacc9a1f45168e841dc44efaff26 | V2 업로드(최신 원본) | SkillActionTable.csv |
| B03 샤이닝 레이 | 2311004 | `icon` | 1 | 0 | 32×32 | 있음 | b7da5dc9ff3b47e88ac52e2032fefa6f | JobSkillTable.IconRUID | JobSkillTable.csv |
| B03 샤이닝 레이 | 2311004 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | c83e80796c744f38ada91f76ba71f640 | MSW팩 |  |
| B03 샤이닝 레이 | 2311004 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 2cf11e013a964756ae828a6d28b7a082 | MSW팩 |  |
| B03 샤이닝 레이 | 2311004 | `effect` | 16 | 960 | 240×272 | 있음 | fce74e9c8ace49e598587c6c96750ccf | V2 업로드(최신 원본) | SkillFxTable.csv |
| B03 샤이닝 레이 | 2311004 | `effect0` | 20 | 1200 | 752×532 | 있음 | e9a374a91d874d1da388f039c3027422 | A단계 업로드(최신 원본) |  |
| B03 샤이닝 레이 | 2311004 | `hit/0` | 8 | 480 | 220×216 | 있음 | 250a2abc854548019ad450c03e912f24 | V2 업로드(최신 원본) | SkillActionTable.csv |
| B03 샤이닝 레이 | 2311004 | `mob` | 3 | 300 | 66×18 | 있음 | ce4a804adb7f43e399d9444095130fdd | MSW팩 | SkillActionTable.csv |
| B04 홀리 매직쉘 | 2311009 | `icon` | 1 | 0 | 32×32 | 있음 | c71f28b127ec4a18975abd3e594bbb7a | JobSkillTable.IconRUID | BossSelectLogic.mlua,JobSkillTable.csv |
| B04 홀리 매직쉘 | 2311009 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B04 홀리 매직쉘 | 2311009 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B04 홀리 매직쉘 | 2311009 | `effect` | 19 | 1140 | 592×484 | 있음 | 52e7923e197e47adb2d51db06d8ecc11 | V2 업로드(최신 원본) | SkillActionTable.csv |
| B04 홀리 매직쉘 | 2311009 | `effect0` | 15 | 900 | 356×344 | 있음 | 4321a03806d640b7ba0dd0fd9d7debbe | A단계 업로드(최신 원본) |  |
| B04 홀리 매직쉘 | 2311009 | `affected` | 10 | 900 | 244×236 | 있음 | dad54448be434505bffc27874f29d8d9 | A단계 업로드(최신 원본) |  |
| B04 홀리 매직쉘 | 2311009 | `affected0` | 10 | 900 | 168×172 | 있음 | b49dfead344a4ef59551d690720da59a | A단계 업로드(최신 원본) |  |
| B04 홀리 매직쉘 | 2311009 | `repeat` | 15 | 0 | 196×196 | 있음 | 7ce7db40234e42028c8f05a8eba57667 | V2 업로드(최신 원본) | BishopCombat.mlua |
| B04 홀리 매직쉘 | 2311009 | `repeat0` | 15 | 0 | 172×172 | 있음 | fc941b1749c546d5818ffb6c03795749 | A단계 업로드(최신 원본) |  |
| B04 홀리 매직쉘 | 2311009 | `number*/*` | 20 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| B05 트라이엄프 페더 | 2311015 | `icon` | 1 | 0 | 32×32 | 있음 | 96d3fac084224a4996b272522f295211 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B05 트라이엄프 페더 | 2311015 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B05 트라이엄프 페더 | 2311015 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B05 트라이엄프 페더 | 2311015 | `effect` | 12(+빈 1) | 1080 | 140×100 | 있음 | cae33aaa2ffd4a208eb2983bdfc1987e | V2 업로드(최신 원본) | SkillActionTable.csv |
| B05 트라이엄프 페더 | 2311015 | `effect0` | 18 | 1080 | 436×412 | 있음 | c9d5c03ba0904778a83e367f66926aaf | A단계 업로드(최신 원본) |  |
| B06 엔젤레이 | 2321007 | `icon` | 1 | 0 | 32×32 | 있음 | 931f9da649c345dda350ad555ecf48b2 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B06 엔젤레이 | 2321007 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | f66b19e452dc44d784a1ba7f8783eb16 | MSW팩 |  |
| B06 엔젤레이 | 2321007 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 2ef70a4688904d8986225dd45365ea47 | MSW팩 |  |
| B06 엔젤레이 | 2321007 | `effect` | 13 | 780 | 620×388 | 있음 | fd904659a9e9429fbbc7ad06464b3ec9 | V2 업로드(최신 원본) | SkillFxTable.csv |
| B06 엔젤레이 | 2321007 | `effect0` | 6(+빈 1) | 780 | 132×156 | 있음 | cc366442f6d9460799d81b4c2fed35b1 | A단계 업로드(최신 원본) |  |
| B06 엔젤레이 | 2321007 | `ball` | 8 | 480 | 292×108 | 있음 | c8aeed11cda64eae9ba6e7fe2b9459bd | A단계 업로드(최신 원본) |  |
| B06 엔젤레이 | 2321007 | `hit/0` | 6 | 360 | 192×172 | 있음 | da7261616fa9484994f2e05bd75ca5ed | V2 업로드(최신 원본) | SkillActionTable.csv |
| B06 엔젤레이 | 2321007 | `affected` | 10 | 900 | 212×212 | 있음 | a79e6892554844cc828c20d3489cf166 | A단계 업로드(최신 원본) |  |
| B07 빅뱅 | 2321001 | `icon` | 1 | 0 | 32×32 | 있음 | b5178c975a694ec3a51106a448fd70dd | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| B07 빅뱅 | 2321001 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | ed3b3345713d4f00b87c99748358cb9d | MSW팩 |  |
| B07 빅뱅 | 2321001 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 92305d510c3f4b798271e3a5aa1c868f | MSW팩 |  |
| B07 빅뱅 | 2321001 | `effect` | 10(+빈 1) | 840 | 352×348 | 있음 | a11a8e90bd60429894dfbadc3e4c4080 | A단계 업로드(최신 원본) |  |
| B07 빅뱅 | 2321001 | `effect0` | 14 | 840 | 376×332 | 있음 | 31750f7d33034c6b8d28d1a197cf73cf | A단계 업로드(최신 원본) |  |
| B07 빅뱅 | 2321001 | `special/0` | 9 | 540 | 284×268 | 있음 | ac530000f07648b2b51bf2f5a12ad96c | A단계 업로드(최신 원본) |  |
| B07 빅뱅 | 2321001 | `special/1` | 9 | 540 | 228×212 | 있음 | acfd5842a3f44bde9e18d82226c9112c | A단계 업로드(최신 원본) |  |
| B07 빅뱅 | 2321001 | `special/2` | 9 | 540 | 228×212 | 있음 | 1140f2c57c9b4a0385960f12a8901499 | A단계 업로드(최신 원본) |  |
| B07 빅뱅 | 2321001 | `hit/0` | 10 | 900 | 192×160 | 있음 | 06a40ae24cd543eaaa895642e505b81e | A단계 업로드(최신 원본) |  |
| B08 바하뮤트 | 2321003 | `icon` | 1 | 0 | 32×32 | 있음 | 1d9c6d52c2ec48ff939207ae1aca1413 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B08 바하뮤트 | 2321003 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | bafb08f724464e0eaddbd9e81f3f54b4 | MSW팩 |  |
| B08 바하뮤트 | 2321003 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 82dda4d97253461bb5c844cec74f7ef6 | MSW팩 |  |
| B08 바하뮤트 | 2321003 | `effect` | 17 | 1530 | 556×432 | 있음 | d6103da6c94b47c384a35cea9ba27cfe | A단계 업로드(최신 원본) |  |
| B08 바하뮤트 | 2321003 | `summon/summoned` | 10 | 900 | 381×338 | 있음 | df53e2ccf567441194a1947b3c2554d5 | A단계 업로드(최신 원본) |  |
| B08 바하뮤트 | 2321003 | `summon/fly` | 12 | 1080 | 232×210 | 있음 | e4506afa48b940a38b397639edca9664 | A단계 업로드(최신 원본) |  |
| B08 바하뮤트 | 2321003 | `summon/stand` | 12 | 1080 | 227×199 | 있음 | c097193e365b47068d0b76f36090d5eb | MSW팩 | BishopCombat.mlua |
| B08 바하뮤트 | 2321003 | `summon/attack1` | 20 | 2400 | 505×432 | 있음 | b64ba9ba2e4c4d8f901a6bea075aa8e6 | A단계 업로드(최신 원본) |  |
| B08 바하뮤트 | 2321003 | `summon/die` | 11 | 0 | 381×372 | 있음 | ec936345c48e4242a1bad580796d3b31 | A단계 업로드(최신 원본) |  |
| B08 바하뮤트 | 2321003 | `hit/0` | 7 | 630 | 171×165 | 있음 | 598a38c6f7d747b9aedf97c18dad6dc7 | MSW팩 | SkillActionTable.csv |
| B09 인피니티 | 2320004 | `icon` | 1 | 0 | 32×32 | 있음 | eaf484bba47e4fdb8f55d13d86faf46a | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| B09 인피니티 | 2320004 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B09 인피니티 | 2320004 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B10 헤븐즈 도어 | 2321052 | `icon` | 1 | 0 | 32×32 | 있음 | efad39b41ddb453eb642a6e83fba4431 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B10 헤븐즈 도어 | 2321052 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | ae72cca1f4de481fa5e95145fe3164d9 | MSW팩 |  |
| B10 헤븐즈 도어 | 2321052 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 8f7da67ba4d043a6979b50c806746aff | MSW팩 |  |
| B10 헤븐즈 도어 | 2321052 | `effect` | 18 | 1080 | 264×300 | 있음 | 7ed4f9d5f19f45f0ae08e31b982d95b9 | A단계 업로드(최신 원본) |  |
| B10 헤븐즈 도어 | 2321052 | `effect0` | 18 | 1080 | 272×348 | 있음 | 7099e4f84671410a9b430e10c76c7367 | MSW팩 |  |
| B10 헤븐즈 도어 | 2321052 | `special` | 14(+빈 1) | 1800 | 800×272 | 있음 | 990d46c71e954c2baa56ea4c42697ad0 | V2 업로드(최신 원본) | SkillFxTable.csv |
| B10 헤븐즈 도어 | 2321052 | `special0` | 30 | 1800 | 1200×852 | 있음 | d22fcdca0998482b95efdceab4f0d2bf | A단계 업로드(최신 원본) |  |
| B10 헤븐즈 도어 | 2321052 | `hit/0` | 10 | 600 | 296×304 | 있음 | 05bf7a0e518f49fda605ccd032d305c2 | V2 업로드(최신 원본) | SkillActionTable.csv |
| B11 어드밴스드 블레스 | 2321005 | `icon` | 1 | 0 | 32×32 | 있음 | e65b2d0a925e448789f67eab8aa9c244 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| B11 어드밴스드 블레스 | 2321005 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 5f097a7471d747a4863e5ec882631191 | MSW팩 |  |
| B11 어드밴스드 블레스 | 2321005 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 995c3513594c4fe9b05f9a8d4676829f | MSW팩 |  |
| B11 어드밴스드 블레스 | 2321005 | `effect` | 12(+빈 1) | 1530 | 360×280 | 있음 | cce389e82c094258aaa064df3ba9baea | A단계 업로드(최신 원본) |  |
| B11 어드밴스드 블레스 | 2321005 | `effect0` | 17 | 1530 | 304×284 | 있음 | f0ce345577f04def90e745f323cf4060 | A단계 업로드(최신 원본) |  |
| B12 프레이 | 400021003 | `icon` | 1 | 0 | 32×32 | 있음 | eed891d0672a43f9ae9d260f5b98b597 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B12 프레이 | 400021003 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 40107934992c407f94a220e88ab7d324 | MSW팩 |  |
| B12 프레이 | 400021003 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 59827fd3c1fd4a44851c19b897b73849 | MSW팩 |  |
| B12 프레이 | 400021003 | `effect` | 11(+빈 1) | 960 | 524×348 | 있음 | b3a91cbab77c401fb405461bc35db192 | V2 업로드(최신 원본) | SkillActionTable.csv |
| B12 프레이 | 400021003 | `effect0` | 18 | 1080 | 640×664 | 있음 | 91a9b49180c0405ea9f6bd931f0cff95 | A단계 업로드(최신 원본) |  |
| B12 프레이 | 400021003 | `effect1` | 18 | 1080 | 640×664 | 있음 | 47758ed9b27340cfb57f0d8ae3937359 | A단계 업로드(최신 원본) |  |
| B12 프레이 | 400021003 | `repeat` | 24 | 1440 | 272×232 | 있음 | c8cdda6ee88d4c8dbbfdbbef00ee2078 | A단계 업로드(최신 원본) |  |
| B12 프레이 | 400021003 | `repeat0` | 24(+빈 1) | 1440 | 252×300 | 있음 | 52ed9c4725a84314b19b4a4a43594a96 | A단계 업로드(최신 원본) |  |
| B12 프레이 | 400021003 | `special` | 6 | 360 | 200×232 | 있음 | b46418e289f542728385a72d33a6e9b2 | A단계 업로드(최신 원본) |  |
| B12 프레이 | 400021003 | `special0` | 6 | 360 | 216×272 | 있음 | 23c4ce8f3ecf4198984b097bb84c452c | A단계 업로드(최신 원본) |  |
| B13 엔젤 오브 제미니 | 400021032 | `icon` | 1 | 0 | 32×32 | 있음 | 2362dffd5b114227b6434b07b21698b0 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B13 엔젤 오브 제미니 | 400021032 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 2330aea29cd44e8585c38851f08fd5b8 | MSW팩 |  |
| B13 엔젤 오브 제미니 | 400021032 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 8f8348a30e5748d897933ab7974014b9 | MSW팩 |  |
| B13 엔젤 오브 제미니 | 400021032 | `effect` | 16 | 960 | 452×444 | 있음 | b1f649486bea422f976df68ff80aa408 | A단계 업로드(최신 원본) |  |
| B13 엔젤 오브 제미니 | 400021032 | `effect0` | 11(+빈 1) | 960 | 392×160 | 있음 | 532fce74712c41f09924e7c284520689 | A단계 업로드(최신 원본) |  |
| B13 엔젤 오브 제미니 | 400021032 | `number*/*` | 200 | 0 | 19×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| B14 피스메이커 | 400021070 | `icon` | 1 | 0 | 32×32 | 있음 | b7aa516d96af462db2eddb1c370af5e4 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| B14 피스메이커 | 400021070 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 6bd67948b26c426da9289c0d1509b4fc | MSW팩 |  |
| B14 피스메이커 | 400021070 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | e9fe9284dc0c4554a35e4aa8e1eb9df0 | MSW팩 |  |
| B14 피스메이커 | 400021070 | `effect` | 24 | 2160 | 668×676 | 있음 | 80a25c0278a9409eb368270dc920ad3b | V2 업로드(최신 원본) | SkillFxTable.csv |
| B14 피스메이커 | 400021070 | `shootobj/layerList/b1` | 16 | 1440 | 324×272 | 있음 | 38becdc7ae334111a3c702a3b5194512 | MSW팩 |  |
| B14 피스메이커 | 400021070 | `affected` | 6 | 540 | 268×264 | 있음 | 7a8f9ddcd3114a83bf47afffa2fdc2f0 | MSW팩 | SkillActionTable.csv |
| B14 피스메이커 | 400021070 | `hit/0` | 8 | 720 | 188×156 | 있음 | 73c1120707ae454b95742c28aaab7154 | V2 업로드(최신 원본) | SkillActionTable.csv |
| B15 디바인 퍼니시먼트 | 400021086 | `icon` | 1 | 0 | 32×32 | 있음 | 3c1471ba763140878c405f2aefa9047a | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| B15 디바인 퍼니시먼트 | 400021086 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 406b3f2b08004998bb50d28481bb14a0 | MSW팩 |  |
| B15 디바인 퍼니시먼트 | 400021086 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 9bffc51394d6406981475558ba9a8763 | MSW팩 |  |
| B15 디바인 퍼니시먼트 | 400021086 | `prepare` | 6 | 360 | 700×640 | 있음 | 1aa895b11b1b4e708e5f549a7ab0dc56 | MSW팩 |  |
| B15 디바인 퍼니시먼트 | 400021086 | `keydown` | 17 | 1020 | 700×616 | 있음 | 0d777c9d3dcd4b939d41b33dea022a88 | V2 업로드(최신 원본) | SkillFxTable.csv |
| B15 디바인 퍼니시먼트 | 400021086 | `keydownend` | 12 | 720 | 700×616 | 있음 | b4134c0268974cbcbc780d46541ecbde | MSW팩 |  |
| B15 디바인 퍼니시먼트 | 400021086 | `hit/0` | 6 | 360 | 220×208 | 있음 | 0d891247e5a844a99ca8a45b7de4052e | V2 업로드(최신 원본) | SkillActionTable.csv |
| B20 힐 | 2301002 | `icon` | 1 | 0 | 32×32 | 있음 | 2df2a094517944f3ae8212750734246b | JobSkillTable.IconRUID | JobSkillTable.csv |
| B20 힐 | 2301002 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 8b935b7d7066493cb462834bbe287c74 | MSW팩 |  |
| B20 힐 | 2301002 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | e0f0640089d745a58b21dba7b12cb869 | MSW팩 |  |
| B20 힐 | 2301002 | `effect` | 14 | 840 | 164×204 | 있음 | ce80510e32bf4e948dc43e2d054f8283 | V2 업로드(최신 원본) | BishopCombat.mlua |
| B20 힐 | 2301002 | `effect0` | 14 | 840 | 484×436 | 있음 | 3cfa5b81ecbe4342a4a54c7d2a87ae82 | A단계 업로드(최신 원본) |  |
| B20 힐 | 2301002 | `affected` | 14 | 840 | 124×196 | 있음 | 5c530ea362ca456ba54e0a9d157ed4ab | V2 업로드(최신 원본) | BishopCombat.mlua |
| B20 힐 | 2301002 | `affected0` | 14 | 840 | 100×196 | 있음 | 4b057d52c4de4a4fae0dca4a7a8d5a67 | A단계 업로드(최신 원본) |  |
| B20 힐 | 2301002 | `hit/0` | 6 | 360 | 136×128 | 있음 | b560e67d55434252acdbbb1574b0cd47 | A단계 업로드(최신 원본) |  |
| B21 제네시스 | 2321008 | `icon` | 1 | 0 | 32×32 | 있음 | 7e72f1563765462f9ac454635259c275 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B21 제네시스 | 2321008 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 187b564cb8dc429f9c35bffeeca875c5 | MSW팩 |  |
| B21 제네시스 | 2321008 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 8a570ee30d534a7cb93d3cc80afc9a72 | MSW팩 |  |
| B21 제네시스 | 2321008 | `effect` | 20 | 1800 | 192×120 | 있음 | f0035d3b88da4c9a91689b9db9c6bf7a | MSW팩 |  |
| B21 제네시스 | 2321008 | `effect0` | 20 | 1800 | 840×596 | 있음 | 622706e12dbc4b28bedfa388f6e0b8cd | V2 업로드(최신 원본) | SkillFxTable.csv |
| B21 제네시스 | 2321008 | `hit/0` | 8 | 480 | 284×216 | 있음 | 4f9276402d1e4f4396695fad734bc23e | V2 업로드(최신 원본) | SkillActionTable.csv |
| B21 제네시스 | 2321008 | `tile/0` | 21 | 1890 | 248×396 | 있음 | b768f22550db47c0b68b7d0e2ed5d729 | A단계 업로드(최신 원본) |  |
| B21 제네시스 | 2321008 | `tile/1` | 21 | 1890 | 304×488 | 있음 | 66e98a1fc1024440bc0c56ed0a92834e | A단계 업로드(최신 원본) |  |
| B21 제네시스 | 2321008 | `tile/2` | 21 | 1890 | 380×608 | 있음 | c96df5e8497e42cab6934a7885ebc00d | A단계 업로드(최신 원본) |  |
| B21 제네시스 | 2321008 | `tile/3` | 21 | 1890 | 248×396 | 있음 | 19bdb7d16256476ea2603b508b3cae0b | A단계 업로드(최신 원본) |  |
| B21 제네시스 | 2321008 | `tile/4` | 21 | 1890 | 304×488 | 있음 | 74318c89159b4371b93033a88e769001 | A단계 업로드(최신 원본) |  |
| B21 제네시스 | 2321008 | `tile/5` | 21 | 1890 | 380×608 | 있음 | 8c175ef236454064ae69ae715439a7cc | A단계 업로드(최신 원본) |  |
| B22 엔젤레이 VI | 2341000 | `icon` | 1 | 0 | 32×32 | 있음 | 8ae5949c1e5b4a82802c04640ee85837 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B22 엔젤레이 VI | 2341000 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 11d1f580c24943d6abaeedc3ba794845 | MSW팩 |  |
| B22 엔젤레이 VI | 2341000 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | c89995d3a35e4227b60825975dbd79fe | MSW팩 |  |
| B22 엔젤레이 VI | 2341000 | `effect` | 19 | 1140 | 536×436 | 있음 | 5d07e35a35f24ad0bf901aa5c0cf17c3 | MSW팩 |  |
| B22 엔젤레이 VI | 2341000 | `effect0` | 20 | 1200 | 652×564 | 있음 | 6247145d88c94f0da0545c0ad0c2042d | MSW팩 |  |
| B22 엔젤레이 VI | 2341000 | `hit/0` | 8 | 720 | 208×208 | 있음 | c1ef53ca585a4c96986a4ebb5b8085e2 | MSW팩 |  |
| B22 엔젤레이 VI | 2341000 | `affected` | 10 | 900 | 212×212 | 있음 | 8d7bdb1e095947e8b506f81291eeab82 | MSW팩 |  |
| B22 엔젤레이 VI | 2341000 | `shootobj/layerList/s1` | 5 | 300 | 468×132 | 있음 | 984ecd139baa49aea03f2b7e0087d04a | MSW팩 |  |
| B22 엔젤레이 VI | 2341000 | `shootobj/layerList/b1` | 8 | 480 | 472×132 | 있음 | 9698bc86f38a4e00898f9909710a920a | MSW팩 |  |
| B22 엔젤레이 VI | 2341000 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| B23 바하뮤트 VI | 2341013 | `icon` | 1 | 0 | 32×32 | 있음 | d740abe9e2f34d5dbed403be205c0661 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B23 바하뮤트 VI | 2341013 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B23 바하뮤트 VI | 2341013 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B23 바하뮤트 VI | 2341013 | `effect` | 17 | 1530 | 444×424 | 있음 | b1fe51725b394d8491cfe099930fcf87 | A단계 업로드(최신 원본) |  |
| B23 바하뮤트 VI | 2341013 | `summon/summoned` | 10 | 1200 | 420×396 | 있음 | bbcadc86fc88434f8ac44205d126ec63 | A단계 업로드(최신 원본) |  |
| B23 바하뮤트 VI | 2341013 | `summon/fly` | 12 | 150 | 350×300 | 있음 | 3139cb7f9f924d0db2a6cd2656e9d002 | A단계 업로드(최신 원본) |  |
| B23 바하뮤트 VI | 2341013 | `summon/stand` | 12 | 1440 | 350×300 | 있음 | a943e14e75f047fda0075e1a8a02368d | A단계 업로드(최신 원본) |  |
| B23 바하뮤트 VI | 2341013 | `summon/attack1` | 20 | 1800 | 581×395 | 있음 | 4d7be57955bc40df869320d0ac3b82e5 | A단계 업로드(최신 원본) |  |
| B23 바하뮤트 VI | 2341013 | `summon/die` | 11 | 1320 | 415×392 | 있음 | 9ba256ee466b4eef87238e89cdd5497b | A단계 업로드(최신 원본) |  |
| B23 바하뮤트 VI | 2341013 | `hit/0` | 9 | 540 | 172×192 | 있음 | 286db847372845428113c6cd0af94235 | A단계 업로드(최신 원본) |  |
| B24 제네시스 VI | 2341009 | `icon` | 1 | 0 | 32×32 | 있음 | 8fa29a145c2b4568a7351acf77c3ace1 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B24 제네시스 VI | 2341009 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B24 제네시스 VI | 2341009 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B24 제네시스 VI | 2341009 | `effect` | 20 | 1800 | 192×120 | 있음 | b6a04db277e94465a738bfe9e107c641 | A단계 업로드(최신 원본) |  |
| B24 제네시스 VI | 2341009 | `effect0` | 20 | 1800 | 876×596 | 있음 | 3304dafdcb9e4d16afe9225cb82c0405 | A단계 업로드(최신 원본) |  |
| B24 제네시스 VI | 2341009 | `special` | 27 | 2430 | 1228×1104 | 있음 | ef11f02cc62a44d5a12db062ecc223fa | A단계 업로드(최신 원본) |  |
| B24 제네시스 VI | 2341009 | `hit/0` | 8 | 720 | 148×140 | 있음 | dc3195ca10e844598fe3e053f3befef4 | A단계 업로드(최신 원본) |  |
| B25 헤븐즈 도어 VI | 2341011 | `icon` | 1 | 0 | 32×32 | 있음 | 308974a8f70f4285a0c4d6bd72b47dd4 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B25 헤븐즈 도어 VI | 2341011 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B25 헤븐즈 도어 VI | 2341011 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B25 헤븐즈 도어 VI | 2341011 | `effect` | 18 | 1080 | 264×352 | 있음 | dab00547b8354eaaa8c3d84ee555f23f | A단계 업로드(최신 원본) |  |
| B25 헤븐즈 도어 VI | 2341011 | `effect0` | 18 | 1080 | 296×340 | 있음 | fb40bf51d8814cf6836b36a06acfe514 | A단계 업로드(최신 원본) |  |
| B25 헤븐즈 도어 VI | 2341011 | `special` | 14(+빈 1) | 1800 | 800×272 | 있음 | d9df48c1d1a54f1f931075403c4d291f | A단계 업로드(최신 원본) |  |
| B25 헤븐즈 도어 VI | 2341011 | `special0` | 30 | 1800 | 1468×1000 | 있음 | 31601caa66d74284a7a9fdf263faec8e | A단계 업로드(최신 원본) |  |
| B25 헤븐즈 도어 VI | 2341011 | `hit/0` | 10 | 600 | 296×292 | 있음 | 9f0662d73bf54749a1515614ddc04ee3 | A단계 업로드(최신 원본) |  |
| B26 홀리 어드밴트 | 2341500 | `icon` | 1 | 0 | 32×32 | 있음 | a03ae1f8574e43c281e249b49806e150 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B26 홀리 어드밴트 | 2341500 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 00dbd0e0ea464697a4fc54ecf51c2a68 | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 6eb74cae122d44c3a252d645f5ebc739 | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `hit/0` | 13 | 780 | 232×212 | 있음 | 864b820a92d34405b4105a7f2475b627 | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/0/pre` | 6(+빈 1) | 3390 | 800×600 | 있음 | 0d32dc2681ef44209ef3294178cf84d0 | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/0/loop` | 16 | 0 | 800×600 | 있음 | 15dcbfaf0fc744b294fc2663723c87ba | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/0/end` | 5 | 0 | 800×600 | 있음 | 3edd01739d0f43ef883a1d8e1f103f2a | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/1/pre` | 6(+빈 1) | 3390 | 1024×768 | 있음 | 9e97746d2e0743688f9b484d1addbb37 | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/1/loop` | 16 | 0 | 1024×768 | 있음 | eb08b964bf82472aaedfbbca219e7f2e | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/1/end` | 5 | 0 | 1024×768 | 있음 | eb1daef6b6f04c61b7b1cbb10b0216d7 | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/2/pre` | 6(+빈 1) | 3390 | 1368×768 | 있음 | 10d444e2af56484aaf724d7000a54767 | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/2/loop` | 16 | 0 | 1368×768 | 있음 | c47cabd80688425c99a29f2382cccbe6 | MSW팩 |  |
| B26 홀리 어드밴트 | 2341500 | `frameEffect/2/end` | 5 | 0 | 1368×768 | 있음 | 49f7b6c23fc645e798f7ce0458b356bc | MSW팩 |  |
| B30 홀리 파운틴 | 2311011 | `icon` | 1 | 0 | 32×32 | 있음 | 178005ae1be943d6bbfe2e2f08cce755 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B30 홀리 파운틴 | 2311011 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 72f846bf30e14bc79c70af8719e2b5d0 | MSW팩 |  |
| B30 홀리 파운틴 | 2311011 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 387ce154d725471d8a599c754b910357 | MSW팩 |  |
| B30 홀리 파운틴 | 2311011 | `effect` | 14 | 840 | 484×296 | 있음 | 428456542f9d4061a55c8b97a5fe5102 | A단계 업로드(최신 원본) |  |
| B30 홀리 파운틴 | 2311011 | `tile/0` | 32 | 2160 | 404×424 | 있음 | 276eeaae79544e9ebdedb167de203dd8 | V2 업로드(최신 원본) | BishopCombat.mlua |
| B30 홀리 파운틴 | 2311011 | `tile/1` | 14 | 840 | 564×360 | 있음 | fff9e06ce52a41faa16508898128bc24 | A단계 업로드(최신 원본) |  |
| B30 홀리 파운틴 | 2311011 | `affected` | 10 | 900 | 180×248 | 있음 | 955c1391cc5a4ae2912547b233f1b624 | V2 업로드(최신 원본) | BishopCombat.mlua |
| B31 홀리 워터 | 2321015 | `icon` | 1 | 0 | 32×32 | 있음 | 4c1e92f509dc448da4f7a72f028c28bb | JobSkillTable.IconRUID | JobSkillTable.csv |
| B31 홀리 워터 | 2321015 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B31 홀리 워터 | 2321015 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| B31 홀리 워터 | 2321015 | `effect` | 13 | 1170 | 324×240 | 있음 | 0198bdc9c8854efbae237b75c809b39e | A단계 업로드(최신 원본) |  |
| B31 홀리 워터 | 2321015 | `effect0` | 13 | 1170 | 416×260 | 있음 | f83d66f6277a4cbd9ebaa191d8a0cbb5 | A단계 업로드(최신 원본) |  |
| B31 홀리 워터 | 2321015 | `tile/0` | 16(+빈 1) | 1530 | 188×148 | 있음 | c1af11597bfe4f61ae3bd3c188e8994d | V2 업로드(최신 원본) | BishopCombat.mlua |
| B31 홀리 워터 | 2321015 | `tile/1` | 8 | 720 | 188×148 | 있음 | 04f5ea22df4546f6bbdc92c32efa284d | A단계 업로드(최신 원본) |  |
| B31 홀리 워터 | 2321015 | `tile/2` | 8 | 720 | 188×148 | 있음 | 4b87c443f3934e8e8726a763da2de2bc | A단계 업로드(최신 원본) |  |
| B31 홀리 워터 | 2321015 | `affected` | 9 | 810 | 204×196 | 있음 | 0cd3e18bc3c44c59b35255bc375732e0 | V2 업로드(최신 원본) | BishopCombat.mlua |
| B31 홀리 워터 | 2321015 | `affected0` | 9 | 810 | 248×168 | 있음 | f48bd992adc54d32bde748012196cfbf | A단계 업로드(최신 원본) |  |
| B31 홀리 워터 | 2321015 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| B32 리저렉션 | 2321006 | `icon` | 1 | 0 | 32×32 | 있음 | f2e47e08409a49c997201a3e9c061063 | JobSkillTable.IconRUID | JobSkillTable.csv |
| B32 리저렉션 | 2321006 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | a310d7b9e8324d0984de23515cc2789f | MSW팩 | SkillTable.csv |
| B32 리저렉션 | 2321006 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | f01a4f34c4464c9a85a75352c6f34c86 | MSW팩 |  |
| B32 리저렉션 | 2321006 | `effect` | 22 | 1320 | 616×472 | 있음 | 4ca8b06651724cacb2d9a1cf779e6954 | V2 업로드(최신 원본) | BishopCombat.mlua |
| B32 리저렉션 | 2321006 | `affected` | 30 | 1800 | 364×348 | 있음 | a877121d50ec4ae185c592750b9f9709 | A단계 업로드(최신 원본) |  |
| B32 리저렉션 | 2321006 | `affected0` | 22 | 1320 | 432×388 | 있음 | e5d5033bb5ff489cb17d54819201e28f | A단계 업로드(최신 원본) |  |
| B33 파운틴 포 엔젤 | 2311014 | `icon` | 1 | 0 | 32×32 | 있음 | e7057b56b74c4c5f83ab958fdf5af223 | 스킬 개편 업로드(2027-01-01, 최신 원본) | JobSkillTable.csv |
| B33 파운틴 포 엔젤 | 2311014 | `summon/summoned` | 20 | 1200 | 498×450 | 있음 | cc23c9e1a8d44794a7269715e6e933ac | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |
| B33 파운틴 포 엔젤 | 2311014 | `summon/stand` | 8 | 800 | 385×360 | 있음 | e3debee05b76483f83fe2e0cada414b8 | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |
| B33 파운틴 포 엔젤 | 2311014 | `summon/attack1` | 16 | 1440 | 592×450 | 있음 | a57ef3e0bb98457db3a9d6e4664d8d46 | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |
| B33 파운틴 포 엔젤 | 2311014 | `summon/die` | 14 | 840 | 564×360 | 있음 | b4d41de58a934dfdb179ab9a9731e76f | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |
| B33 파운틴 포 엔젤 | 2311014 | `hit/0` | 8 | 480 | 316×230 | 있음 | 22731a8264e2423c95816da712ff3f73 | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |

## NightLord

| 스킬 | 원본 | 노드 | 프레임 | 합계ms | 최대 크기 | 상태 | RUID | 출처 | 사용처 |
|---|---|---|---|---|---|---|---|---|---|
| N01 럭키 세븐 | 4001344 | `icon` | 1 | 0 | 32×32 | 있음 | a14d2ff690ee4bbd8d90023070372f91 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N01 럭키 세븐 | 4001344 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 1b1ac0cdfa4042679aa4caa6fcd0fc0b | MSW팩 |  |
| N01 럭키 세븐 | 4001344 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 72fb4ac01cc3459b97c403c6dbfb534e | MSW팩 |  |
| N01 럭키 세븐 | 4001344 | `effect` | 11(+빈 1) | 660 | 472×256 | 있음 | 0ae88fa494e743158da6ddb81c0c55f2 | SkillFxTable | SkillActionTable.csv,SkillFxTable.csv |
| N01 럭키 세븐 | 4001344 | `hit/0` | 11 | 660 | 192×176 | 있음 | c5e3a589777348a8879d95b40e5a39f6 | A단계 업로드(최신 원본) |  |
| N02 드레인 | 21101005 | `icon` | 1 | 0 | 32×32 | 있음 | b2c8721009e24a088730ec6aeb495553 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| N02 드레인 | 21101005 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | b511edeedf2041e2be2ed6f39a50641e | MSW팩 | EngraveTable.csv,TalentTable.csv |
| N02 드레인 | 21101005 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 2bc7c9552aba48898a9ed8bf2b517075 | MSW팩 |  |
| N02 드레인 | 21101005 | `effect` | 13 | 1170 | 316×244 | 있음 | e05dc23132a54fada78d645dff56d5b2 | A단계 업로드(최신 원본) |  |
| N02 드레인 | 21101005 | `effect0` | 13 | 1170 | 408×368 | 있음 | 0c60da00951241a296214ab314922d10 | A단계 업로드(최신 원본) |  |
| N02 드레인 | 21101005 | `affected` | 11(+빈 1) | 660 | 140×128 | 있음 | 1095faa4f66840aea2ffafe70c61f1e8 | A단계 업로드(최신 원본) |  |
| N02 드레인 | 21101005 | `affected0` | 11 | 660 | 76×72 | 있음 | 220b76e760c84dc78feed2a87f51aa1b | A단계 업로드(최신 원본) |  |
| N03 트리플 스로우 | 4111010 | `icon` | 1 | 0 | 32×32 | 있음 | ca6e8bfe0fbe40bea93e2ef2879ce12f | JobSkillTable.IconRUID | JobSkillTable.csv |
| N03 트리플 스로우 | 4111010 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N03 트리플 스로우 | 4111010 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N03 트리플 스로우 | 4111010 | `hit/0` | 7 | 420 | 124×112 | 있음 | 083fcf87cca44b209979620e6e4b0c7c | V2 업로드(최신 원본) | SkillActionTable.csv |
| N03 트리플 스로우 | 4111010 | `effect` | 8(+빈 1) | 870 | 188×108 | 있음 | 80725dcc21544a64aa69e86d30892cce | V2 업로드(최신 원본) | SkillFxTable.csv |
| N04 쉐도우 파트너 | 4111002 | `icon` | 1 | 0 | 32×32 | 있음 | 51094b0a68474379ab5d392c89afde9d | JobSkillTable.IconRUID | JobSkillTable.csv |
| N04 쉐도우 파트너 | 4111002 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | c6ce60523c954791af5632da796cca7c | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | ceb5acf6c23742b3911f30e12f7527ab | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `effect` | 16 | 960 | 296×240 | 있음 | 8ef08d990aeb452bad114479f6bc76fd | MSW팩 | SkillActionTable.csv |
| N04 쉐도우 파트너 | 4111002 | `special/walk1` | 4 | 0 | 60×84 | 있음 | 74c3a6b4f33e481ebdd241d1cd92370e | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/walk2` | 4 | 0 | 60×84 | 있음 | bce3238cb89c454bbd9798eb92286ba5 | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/stand1` | 3 | 0 | 60×84 | 있음 | f4aba8c33f204125a231595006d84b4a | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/stand2` | 3 | 0 | 60×84 | 있음 | 85497bc859ae45a29a0aea551ce8345b | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/alert` | 3 | 0 | 60×84 | 있음 | 07002b4e493048e9a5f857b02e3ba51c | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingO1` | 3 | 0 | 76×84 | 있음 | edfb3dd0204f49e1a5dfac95520439b8 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingO2` | 3 | 0 | 72×84 | 있음 | 07531c9679d44f7992d7c66871b5f551 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingO3` | 3 | 0 | 72×80 | 있음 | fc164d4b226e4a22bab992992cdfdd4c | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingOF` | 4 | 0 | 76×88 | 있음 | 1e8698fd912644f28458031b25a62827 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingT1` | 3 | 0 | 76×84 | 있음 | 04fec532f4f74ffb9741ebafe2526201 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingT2` | 3 | 0 | 80×84 | 있음 | af61463a604f437bb9e5c782992622fb | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingT3` | 3 | 0 | 72×84 | 있음 | 15a76a6ee450459a97fe44e3ad9283d0 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingTF` | 4 | 0 | 80×84 | 있음 | 9212c14c063e4d4ca27dc1cb1dfc5edf | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingP1` | 3 | 0 | 76×84 | 있음 | 115a328173d840c2ab3757c6816eae78 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingP2` | 3 | 0 | 80×84 | 있음 | e2d1a0a592ec485c8af9cf82e8bdf9ca | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/swingPF` | 4 | 0 | 68×96 | 있음 | 8d3c203a44b4486aae2b19133ca794ab | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/stabO1` | 2 | 0 | 72×80 | 있음 | 8736f22509854a2a873a12da0bdea57a | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/stabO2` | 2 | 0 | 76×84 | 있음 | 087ddd3b2038432d8477a9ce1d2a4977 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/stabOF` | 3 | 0 | 80×80 | 있음 | 087d665af45a4c7994fe652eb0ad16a1 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/stabT1` | 3 | 0 | 76×80 | 있음 | df7c1492de864fea852ce8f4aa45de58 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/stabT2` | 3 | 0 | 76×80 | 있음 | 2fdbfcd7056d45fb80009e1f79d3f404 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/stabTF` | 4 | 0 | 76×96 | 있음 | 86a6af2b709245e7a6da1ec30ce67ff3 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/shoot1` | 3 | 0 | 68×84 | 있음 | f72d242125aa40f09bce04b9881b1423 | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/shoot2` | 5 | 0 | 60×84 | 있음 | 05969cc0bb60409ebb4c1b4ef059eb0a | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/shootF` | 3 | 0 | 72×84 | 있음 | 1760108d7e904933a91168b568f91a9d | MSW팩 | TowerPlayer.mlua |
| N04 쉐도우 파트너 | 4111002 | `special/proneStab` | 2 | 0 | 80×56 | 있음 | 06184b0d6c0446c6944827222843b399 | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/prone` | 1 | 0 | 80×56 | 있음 | b2f59f93c37a436a90d9cf07f7e3a9aa | A단계 업로드(최신 원본) |  |
| N04 쉐도우 파트너 | 4111002 | `special/heal` | 3 | 0 | 64×84 | 있음 | f713b8efdada4fd2ab5235331d510a7d | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/fly` | 2 | 0 | 60×88 | 있음 | cbd3663877364d2cafeae1dffb1e553c | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/jump` | 1 | 0 | 60×84 | 있음 | 4ebf7a4d170a459eae64169d8d7ce3f6 | A단계 업로드(최신 원본) |  |
| N04 쉐도우 파트너 | 4111002 | `special/sit` | 1 | 0 | 60×76 | 있음 | 01e4c66f2d4c4eaf864a1ba78eac4220 | A단계 업로드(최신 원본) |  |
| N04 쉐도우 파트너 | 4111002 | `special/ladder` | 2 | 0 | 60×84 | 있음 | 05bf354c21e74f7681deac6f206f2704 | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/rope` | 2 | 0 | 60×88 | 있음 | 311af551050744debb1c5acf7b8e268d | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/dead` | 8 | 480 | 172×204 | 있음 | 047034471b114485a61db165765e6f19 | A단계 업로드(최신 원본) |  |
| N04 쉐도우 파트너 | 4111002 | `special/create2` | 3 | 0 | 60×84 | 있음 | 05499d721177498e885838d0bd3a1a65 | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/create2_s` | 3 | 0 | 60×84 | 있음 | cf32b97977bb48808e4bc7b776beb7dd | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/create2_f` | 3 | 0 | 60×84 | 있음 | f1822d8abd57469bab2d960b8f6e9e98 | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/create3` | 3 | 0 | 60×84 | 있음 | e5978d8b9e5e41fb87ed8d653e9b3226 | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/create3_s` | 3 | 0 | 60×84 | 있음 | 8630406a2835471a9e7a5a6e3bed534b | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/create3_f` | 3 | 0 | 60×84 | 있음 | 29ab2868e672445b8af3659f9fe31d93 | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/create4` | 3 | 0 | 60×84 | 있음 | c240e1f5f78249c596b9de485d797d3c | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/create4_s` | 3 | 0 | 60×84 | 있음 | ec87df9527ba4b39b6cd5fa54aebdefb | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/create4_f` | 3 | 0 | 60×84 | 있음 | 624bf7a277b54b74a00f0b2b456ca016 | MSW팩 |  |
| N04 쉐도우 파트너 | 4111002 | `special/aura` | 16 | 960 | 92×92 | 있음 | d100562a902644b1b06370cce8df460c | A단계 업로드(최신 원본) |  |
| N04 쉐도우 파트너 | 4111002 | `special/summoned` | 12(+빈 1) | 1320 | 132×144 | 있음 | 6ce03e967f7f4c7694450e2e17e99232 | A단계 업로드(최신 원본) |  |
| N05 다크 플레어 | 4111007 | `icon` | 1 | 0 | 32×32 | 있음 | 2e459dfac38b463790f45e7b93318dac | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| N05 다크 플레어 | 4111007 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N05 다크 플레어 | 4111007 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N05 다크 플레어 | 4111007 | `effect` | 16 | 1020 | 588×520 | 있음 | bfb9a2d9f8544da381647380e31d7e45 | A단계 업로드(최신 원본) |  |
| N05 다크 플레어 | 4111007 | `summon/summoned` | 11 | 660 | 848×540 | 있음 | 3c8097a087834f0cac70e678a0ec24c7 | A단계 업로드(최신 원본) |  |
| N05 다크 플레어 | 4111007 | `summon/stand` | 16 | 960 | 848×540 | 있음 | d10160b3596b4e1f9182640b1f72ee4f | V2 업로드(최신 원본) | JobCombat.mlua |
| N05 다크 플레어 | 4111007 | `summon/die` | 12 | 930 | 888×556 | 있음 | 86c17d32a9aa4be08f665f58bf47f7f6 | A단계 업로드(최신 원본) |  |
| N05 다크 플레어 | 4111007 | `hit/0` | 8 | 480 | 192×188 | 있음 | 2945a3857f9748f482a07837c03dac13 | V2 업로드(최신 원본) | SkillActionTable.csv |
| N06 쿼드러플 스로우 | 4121013 | `icon` | 1 | 0 | 32×32 | 있음 | 01f07b9ebf474d3eb72be936541a2eaf | JobSkillTable.IconRUID | JobSkillTable.csv |
| N06 쿼드러플 스로우 | 4121013 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N06 쿼드러플 스로우 | 4121013 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N06 쿼드러플 스로우 | 4121013 | `effect` | 9(+빈 1) | 810 | 276×196 | 있음 | eab225f549994cfe8a5e5fdc39629e5a | V2 업로드(최신 원본) | SkillFxTable.csv |
| N06 쿼드러플 스로우 | 4121013 | `hit/0` | 9 | 540 | 144×140 | 있음 | 48dad679ded14274a15555eec4d889b1 | V2 업로드(최신 원본) | JobCombat.mlua,SkillActionTable.csv |
| N07 써든레이드 | 4121016 | `icon` | 1 | 0 | 32×32 | 있음 | 31093668ecaa469b960926e902d51a45 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N07 써든레이드 | 4121016 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N07 써든레이드 | 4121016 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N07 써든레이드 | 4121016 | `effect` | 29 | 1410 | 876×636 | 있음 | e767a7e6bb8d427e8eaaf7e15cbfcf1d | V2 업로드(최신 원본) | SkillFxTable.csv |
| N07 써든레이드 | 4121016 | `effect0` | 31 | 1470 | 1060×724 | 있음 | e7537a869fd84a1faa65ef9497070c69 | A단계 업로드(최신 원본) |  |
| N07 써든레이드 | 4121016 | `hit/0` | 6 | 360 | 276×252 | 있음 | 10275be6f0ae47dab2ea64a0261e8221 | V2 업로드(최신 원본) | JobCombat.mlua,SkillActionTable.csv |
| N08 쇼다운 챌린지 | 4121017 | `icon` | 1 | 0 | 32×32 | 있음 | 2e7e0a0666ac464da06f5344ac1fd443 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N08 쇼다운 챌린지 | 4121017 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N08 쇼다운 챌린지 | 4121017 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N08 쇼다운 챌린지 | 4121017 | `effect` | 25 | 1500 | 816×412 | 있음 | 48f30d301cb24fce861a4e786708214e | V2 업로드(최신 원본) | SkillFxTable.csv |
| N08 쇼다운 챌린지 | 4121017 | `hit/0` | 7 | 630 | 225×216 | 있음 | c96d5b98569d485895ab29e274ae5b55 | V2 업로드(최신 원본) | SkillActionTable.csv |
| N08 쇼다운 챌린지 | 4121017 | `mob` | 8 | 960 | 80×56 | 있음 | 466400584a5c4185b0d38e436fc4db42 | V2 업로드(최신 원본) | SkillActionTable.csv |
| N09 다크 사이트 | 4001003 | `icon` | 1 | 0 | 32×32 | 있음 | ae6ed4be8e0e4c5c9eb19326bb0f8fce | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| N09 다크 사이트 | 4001003 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N09 다크 사이트 | 4001003 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N09 다크 사이트 | 4001003 | `effect` | 8 | 480 | 124×128 | 있음 | f239ea9fdf284103b417d9a0c5928503 | A단계 업로드(최신 원본) |  |
| N10 포 시즌 | 4121052 | `icon` | 1 | 0 | 32×32 | 있음 | 1ba86d9b79a2422f805007284f109bf2 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N10 포 시즌 | 4121052 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N10 포 시즌 | 4121052 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N10 포 시즌 | 4121052 | `effect` | 26 | 1590 | 704×440 | 있음 | e7f8d54434c646a6a8927da9f7bbc598 | V2 업로드(최신 원본) | SkillFxTable.csv |
| N10 포 시즌 | 4121052 | `hit/0` | 8 | 480 | 328×252 | 있음 | aa25b4dd91f548bcb0f1df88a539f425 | V2 업로드(최신 원본) | SkillActionTable.csv |
| N11 블리딩 톡신 | 4121054 | `icon` | 1 | 0 | 32×32 | 있음 | f2622075598c4d3dbc98640be7eb34c9 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| N11 블리딩 톡신 | 4121054 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | ed1fc3c513fb423782b031252136c218 | MSW팩 |  |
| N11 블리딩 톡신 | 4121054 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | e334e44555b34e89a6ec59a716af76c0 | MSW팩 |  |
| N11 블리딩 톡신 | 4121054 | `effect` | 21 | 1410 | 292×292 | 있음 | cd59a17aeb45447fba1d6a6186128bc6 | MSW팩 | SkillActionTable.csv |
| N11 블리딩 톡신 | 4121054 | `repeat` | 8 | 660 | 76×76 | 있음 | bca357c962e947ee86ff16afa4885749 | A단계 업로드(최신 원본) |  |
| N11 블리딩 톡신 | 4121054 | `mob` | 8 | 660 | 76×76 | 있음 | 4125c504c63044b299002fa5f7c4bfcf | A단계 업로드(최신 원본) |  |
| N11 베놈 버스트 | 400041000 | `mob5` | 8 | 0 | 96×88 | 있음 | 0a1116e4c8db41d38bd45d28e89d7276 | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |
| N12 래피드 스로우 | 400041059 | `icon` | 1 | 0 | 32×32 | 있음 | 59669089f1b44a0f8b4a981275674168 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| N12 래피드 스로우 | 400041059 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | a367a8ad81724497af5a7e2afe364f35 | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 0548de3c3209448689a9f4cb75d58b37 | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `shootobj/layerList/b1` | 6 | 360 | 244×80 | 있음 | 610e972a2ad84dd8ae7fc0fc657b0f88 | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `shootobj/layerList/b2` | 6 | 360 | 316×104 | 있음 | e4ab601a95c14da8be7b206db4f2baa3 | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `shootobj/layerList/b3` | 6 | 360 | 396×128 | 있음 | 6aacb9de856e4089a81dde066f276eb6 | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `special` | 8 | 480 | 764×424 | 있음 | 24aa62d2a57c4c1d99a8e820f625255f | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `special2` | 4 | 240 | 804×424 | 있음 | ae47c38551824f9f98216bc7c3c7cffa | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `prepare` | 4 | 240 | 452×252 | 있음 | b2392c1678d2406bacc80508cc88d2bf | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `keydown` | 8 | 480 | 1152×516 | 있음 | 5af81380418c44b5b973d0f55112a59b | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `keydownend` | 4 | 240 | 804×424 | 있음 | db3ba54e55bf4236972e4650ad02b176 | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `hit/0` | 10 | 600 | 116×112 | 있음 | aaa5b40a728646059f4cc8086ee10aa5 | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `hit/1` | 10 | 600 | 148×144 | 있음 | e52c490a88a048b58540dc37d743d174 | MSW팩 |  |
| N12 래피드 스로우 | 400041059 | `hit/2` | 10 | 600 | 184×180 | 있음 | 8b821f892b3044a48b9a4d8eab3f5600 | MSW팩 |  |
| N13 쉐도우 스피어 | 400041008 | `icon` | 1 | 0 | 32×32 | 있음 | f8d19df09dab415aa3cfd6439ff96d4a | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| N13 쉐도우 스피어 | 400041008 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 250e6393e4f4408fb6a9f6a93a781b5a | MSW팩 |  |
| N13 쉐도우 스피어 | 400041008 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 256369d73af840dc919ce5510dd1da2c | MSW팩 |  |
| N13 쉐도우 스피어 | 400041008 | `hit/0` | 5 | 450 | 180×176 | 있음 | a84e64f94f5e474a9447c489a134f61b | MSW팩 | SkillActionTable.csv |
| N13 쉐도우 스피어 | 400041008 | `hit/1` | 5 | 450 | 180×176 | 있음 | 909e7739f387493bb09d92b2e281377b | MSW팩 |  |
| N13 쉐도우 스피어 | 400041008 | `hit/2` | 5 | 450 | 180×176 | 있음 | dbd1002230684cd2b3749318941da1b0 | MSW팩 |  |
| N13 쉐도우 스피어 | 400041008 | `hit/3` | 5 | 450 | 180×176 | 있음 | 4034aab946474a47ac6e6bd104458275 | MSW팩 |  |
| N13 쉐도우 스피어 | 400041008 | `hit/4` | 5 | 450 | 180×176 | 있음 | 96340c196fe94007bcf5b67384e84e3a | MSW팩 |  |
| N13 쉐도우 스피어 | 400041008 | `effect` | 9 | 810 | 208×94 | 있음 | ebbfce8d29f64b5f815adb020538124d | MSW팩 | SkillActionTable.csv |
| N13 쉐도우 스피어 | 400041008 | `effect0` | 12 | 1080 | 276×377 | 있음 | e6639f1f77ca49d78e64df57b78290cd | MSW팩 |  |
| N14 풍마수리검 | 400041020 | `icon` | 1 | 0 | 32×32 | 있음 | 459228cf9906473d91d0df063132f3dd | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| N14 풍마수리검 | 400041020 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | cf9cf7d48c2b46e7842c5f387b9e7d74 | MSW팩 |  |
| N14 풍마수리검 | 400041020 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 2c3765eb621c4ae0b22171b63314fe86 | MSW팩 |  |
| N14 풍마수리검 | 400041020 | `effect` | 13(+빈 6) | 780 | 620×508 | 있음 | a16b8a10ee9447c4870da3b9f97aeef6 | SkillFxTable | SkillFxTable.csv |
| N14 풍마수리검 | 400041020 | `effect0` | 11 | 660 | 404×396 | 있음 | 5ffff418b9f34e608673125e5afc84f9 | SkillFxTable | SkillFxTable.csv |
| N14 풍마수리검 | 400041020 | `shootobj/layerList/b1` | 6 | 360 | 400×316 | 있음 | 564d50452ba34719815ae3c6ef6b8f2f | MSW팩 |  |
| N14 풍마수리검 | 400041020 | `shootobj/layerList/c1` | 6 | 240 | 460×460 | 있음 | 6214486bfe8b48de84cdeee3ec6b2a98 | MSW팩 |  |
| N14 풍마수리검 | 400041020 | `shootobj/layerList/e1` | 18 | 1080 | 612×580 | 있음 | a5958d56ab414e7596f37ad7497e6c49 | MSW팩 |  |
| N14 풍마수리검 | 400041020 | `hit/0` | 6 | 360 | 248×248 | 있음 | cd78f86bb3cb40ebb40ecfcfa8a0240f | MSW팩 | SkillActionTable.csv |
| N15 다크로드의 비전서 | 400041038 | `icon` | 1 | 0 | 32×32 | 있음 | 0bcae39ae28e4f24905bcf33ecd479b6 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N15 다크로드의 비전서 | 400041038 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 10d1b1e36334455896b56ec0c8be3294 | MSW팩 |  |
| N15 다크로드의 비전서 | 400041038 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 8ea76131df034832b8b6c18c20057df1 | MSW팩 |  |
| N15 다크로드의 비전서 | 400041038 | `effect` | 14 | 1260 | 312×204 | 있음 | 7d9deeaa726c4332a94b8f4479b486e8 | MSW팩 | SkillActionTable.csv |
| N15 다크로드의 비전서 | 400041038 | `summon/summoned` | 17 | 1530 | 1028×700 | 있음 | e84578faf46845c19170b51c529cc04d | MSW팩 | JobCombat.mlua |
| N15 다크로드의 비전서 | 400041038 | `summon/die` | 23 | 2070 | 1784×1308 | 있음 | 12c722e89f324384bc18b55e4d4a6d16 | MSW팩 | JobCombat.mlua |
| N15 다크로드의 비전서 | 400041038 | `summon/die/info/hit` | 9 | 810 | 240×184 | 있음 | 2da2c87bcb414b1bbbb1fe42ddf1a731 | MSW팩 |  |
| N15 다크로드의 비전서 | 400041038 | `summon/stand` | 10 | 900 | 976×700 | 있음 | 5f5cb243d03e4bfc99852f72b9da6ff3 | MSW팩 | JobCombat.mlua |
| N20 슈리켄 버스트 | 4101013 | `icon` | 1 | 0 | 32×32 | 있음 | 3bff9370604c46e98dbd74c4bc3bfc3e | JobSkillTable.IconRUID | JobSkillTable.csv |
| N20 슈리켄 버스트 | 4101013 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N20 슈리켄 버스트 | 4101013 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N20 슈리켄 버스트 | 4101013 | `effect` | 10 | 900 | 212×112 | 있음 | a814d43f8d974881aaa0ab41d6b21e1c | V2 업로드(최신 원본) | SkillFxTable.csv |
| N20 슈리켄 버스트 | 4101013 | `shootobj/layerList/b1` | 8 | 480 | 163×53 | 있음 | 5071165a29994d2aa943e4b4987be066 | A단계 업로드(최신 원본) |  |
| N20 슈리켄 버스트 | 4101013 | `hit/0` | 7 | 630 | 113×110 | 있음 | 9a77f0809f2448479c15d52c46c3fb11 | A단계 업로드(최신 원본) |  |
| N21 윈드 탈리스만 | 4101010 | `icon` | 1 | 0 | 32×32 | 있음 | 2dbfbe5629b54d4bb23709ff0f996976 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N21 윈드 탈리스만 | 4101010 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 80c448a56af749b49621f5cc452a45fa | MSW팩 |  |
| N21 윈드 탈리스만 | 4101010 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 5bfa91e333a8464dac8e4aa0bce5f9db | MSW팩 |  |
| N21 윈드 탈리스만 | 4101010 | `effect` | 14(+빈 1) | 1080 | 332×260 | 있음 | b0b1430f86784a4ead74a5070df849f1 | A단계 업로드(최신 원본) |  |
| N21 윈드 탈리스만 | 4101010 | `ball` | 8 | 960 | 232×100 | 있음 | 1037814f14c842e2a3a1a3846328bca9 | A단계 업로드(최신 원본) |  |
| N21 윈드 탈리스만 | 4101010 | `hit/0` | 7 | 420 | 116×112 | 있음 | 4c5035d05cd545bb925a18bbfdd3b543 | A단계 업로드(최신 원본) |  |
| N22 슈리켄 챌린지 | 4111015 | `icon` | 1 | 0 | 32×32 | 있음 | 3bff9370604c46e98dbd74c4bc3bfc3e | JobSkillTable.IconRUID | JobSkillTable.csv |
| N22 슈리켄 챌린지 | 4111015 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | af021fc9b45a407993a0ff3dec06f123 | MSW팩 |  |
| N22 슈리켄 챌린지 | 4111015 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 772a5ff67ed54dde96a076954714f056 | MSW팩 |  |
| N22 슈리켄 챌린지 | 4111015 | `effect` | 18 | 1170 | 488×316 | 있음 | e7ee08ff8d314ca38c749687e96a4d71 | SkillFxTable | SkillFxTable.csv |
| N22 슈리켄 챌린지 | 4111015 | `hit/0` | 5 | 450 | 148×136 | 있음 | 4513a1d0bd774cfe9aa02dd5f5f1db95 | A단계 업로드(최신 원본) |  |
| N23 스로우 블래스팅 | 400041061 | `icon` | 1 | 0 | 32×32 | 있음 | 05cc8b50647743038b09f638efd2a5e4 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N23 스로우 블래스팅 | 400041061 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 1eca4ead74a64423ad292388263f82fe | MSW팩 |  |
| N23 스로우 블래스팅 | 400041061 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 561dd74e3efd4d86912fcb29a2684541 | MSW팩 |  |
| N23 스로우 블래스팅 | 400041061 | `effect` | 10(+빈 1) | 1260 | 708×672 | 있음 | 45836bbc70344b258ed3afb7ed864bd1 | MSW팩 |  |
| N23 스로우 블래스팅 | 400041061 | `effect0` | 13 | 720 | 752×356 | 있음 | 434fc1741d6040409f06c84551d3ffdf | MSW팩 |  |
| N23 스로우 블래스팅 | 400041061 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| N24 스프레드 스로우 | 400041001 | `icon` | 1 | 0 | 32×32 | 있음 | 2a37a81410e14d9c8f11419e324c4375 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N24 스프레드 스로우 | 400041001 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | f39590e2d8eb492d90f1a8489904755f | MSW팩 |  |
| N24 스프레드 스로우 | 400041001 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 090d7fef993246dfae03e99fedeca210 | MSW팩 |  |
| N24 스프레드 스로우 | 400041001 | `effect` | 13 | 1560 | 324×300 | 있음 | 407561ec585b417abd0fc941623b48d0 | MSW팩 |  |
| N25 쿼드러플 스로우 VI | 4141000 | `icon` | 1 | 0 | 32×32 | 있음 | 099dfb8f493747d98cbe48861cf1a852 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N25 쿼드러플 스로우 VI | 4141000 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 2526fba3574f430ebbdade928a805889 | MSW팩 |  |
| N25 쿼드러플 스로우 VI | 4141000 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 775c4b83823a41808103b9e7b6aea726 | MSW팩 |  |
| N25 쿼드러플 스로우 VI | 4141000 | `effect` | 9 | 810 | 432×340 | 있음 | a2d1ce9a54bb4db68db75e1df9ba0a29 | MSW팩 |  |
| N25 쿼드러플 스로우 VI | 4141000 | `effect0` | 9 | 810 | 296×212 | 있음 | 8e6d84dc3bb84c3abe879766329355c4 | MSW팩 |  |
| N25 쿼드러플 스로우 VI | 4141000 | `hit/0` | 9 | 540 | 144×140 | 있음 | 3b62cf2bef464d5296c759e1091b38ad | MSW팩 |  |
| N25 쿼드러플 스로우 VI | 4141000 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| N26 쇼다운 챌린지 VI | 4141005 | `icon` | 1 | 0 | 32×32 | 있음 | 5bb1f6192b7840c2931ed2ad0ea0754f | JobSkillTable.IconRUID | JobSkillTable.csv |
| N26 쇼다운 챌린지 VI | 4141005 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N26 쇼다운 챌린지 VI | 4141005 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N26 쇼다운 챌린지 VI | 4141005 | `effect` | 28 | 1680 | 1092×548 | 있음 | 5c4f0859dfa54c159124383d0ff566c6 | A단계 업로드(최신 원본) |  |
| N26 쇼다운 챌린지 VI | 4141005 | `hit/0` | 8 | 720 | 284×288 | 있음 | 5dbfb88459924d53aaa7ae599f49b258 | A단계 업로드(최신 원본) |  |
| N26 쇼다운 챌린지 VI | 4141005 | `mob` | 8 | 960 | 120×132 | 있음 | 3b47d68048314187ae6aaada2af56918 | A단계 업로드(최신 원본) |  |
| N27 써든레이드 VI | 4141008 | `icon` | 1 | 0 | 32×32 | 있음 | 3d9ea2d926724029a1743db596e37234 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N27 써든레이드 VI | 4141008 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N27 써든레이드 VI | 4141008 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N27 써든레이드 VI | 4141008 | `effect` | 20(+빈 1) | 1350 | 952×776 | 있음 | e8959a20a34f4b45b0b30c3160ba2663 | A단계 업로드(최신 원본) |  |
| N27 써든레이드 VI | 4141008 | `effect0` | 35 | 1890 | 960×732 | 있음 | 1c8c824596c44fa2bff1e0417eec705f | A단계 업로드(최신 원본) |  |
| N27 써든레이드 VI | 4141008 | `hit/0` | 9 | 540 | 196×188 | 있음 | 70ef41f6e12d43a089979608eb634a04 | A단계 업로드(최신 원본) |  |
| N28 포 시즌 VI | 4141009 | `icon` | 1 | 0 | 32×32 | 있음 | 0b6a93f0b99440378108272e13e1d50b | JobSkillTable.IconRUID | JobSkillTable.csv |
| N28 포 시즌 VI | 4141009 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N28 포 시즌 VI | 4141009 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| N28 포 시즌 VI | 4141009 | `effect` | 37 | 2220 | 888×696 | 있음 | d8f77200322d45e6abeb567970e8cd3c | A단계 업로드(최신 원본) |  |
| N28 포 시즌 VI | 4141009 | `hit/0` | 8 | 480 | 376×252 | 있음 | 8633a8dfa631419a848ee85475ed6fcc | A단계 업로드(최신 원본) |  |
| N29 생사여탈 | 4141500 | `icon` | 1 | 0 | 32×32 | 있음 | 32f2a58d064445afbc190dacb9b68b82 | JobSkillTable.IconRUID | JobSkillTable.csv |
| N29 생사여탈 | 4141500 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 7b78ba38e7a04958a4ff246fbfd1cb3e | MSW팩 |  |
| N29 생사여탈 | 4141500 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 46b23fe0d9a445c49d03f6aebdbde26f | MSW팩 |  |
| N29 생사여탈 | 4141500 | `hit/0` | 8 | 480 | 216×208 | 있음 | 32f197beab1247bb819885aeac99f2c0 | MSW팩 |  |
| N30 스로우 블래스팅 | 400041061 | `icon` | 1 | 0 | 32×32 | 있음 · 중복 | 09f00dcb17bc49778646ef444ae4d68c | JobSkillTable.IconRUID | JobSkillTable.csv |
| N30 스로우 블래스팅 | 400041061 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 · 중복 | 1eca4ead74a64423ad292388263f82fe | MSW팩 |  |
| N30 스로우 블래스팅 | 400041061 | `iconDisabled` | 1 | 0 | 32×32 | 있음 · 중복 | 561dd74e3efd4d86912fcb29a2684541 | MSW팩 |  |
| N30 스로우 블래스팅 | 400041061 | `effect` | 10(+빈 1) | 1260 | 708×672 | 있음 · 중복 | 45836bbc70344b258ed3afb7ed864bd1 | MSW팩 |  |
| N30 스로우 블래스팅 | 400041061 | `effect0` | 13 | 720 | 752×356 | 있음 · 중복 | 434fc1741d6040409f06c84551d3ffdf | MSW팩 |  |
| N30 스로우 블래스팅 | 400041061 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| N31 마크 오브 어쌔신 | 400004650 | `icon` | 1 | 0 | 32×32 | 있음 | 00000001c90033005b927e28db38b0a4 | 스킬 개편 업로드(2027-01-01, 최신 원본) | JobSkillTable.csv |

## Bowmaster

| 스킬 | 원본 | 노드 | 프레임 | 합계ms | 최대 크기 | 상태 | RUID | 출처 | 사용처 |
|---|---|---|---|---|---|---|---|---|---|
| A01 애로우 블로우 | 3001004 | `icon` | 1 | 0 | 32×32 | 있음 | 8d4e4147a8564e5294b1cee3d80306bf | JobSkillTable.IconRUID | JobSkillTable.csv |
| A01 애로우 블로우 | 3001004 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 3f0ca15a193b4933acce1332cbccf20d | MSW팩 |  |
| A01 애로우 블로우 | 3001004 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | b84092d6201f4bc1b04789f0ac7b2d60 | MSW팩 |  |
| A01 애로우 블로우 | 3001004 | `effect` | 16 | 960 | 360×220 | 있음 | 2ed6be9152eb4bf0b22f4ca6e6fff9fe | SkillFxTable | SkillActionTable.csv,SkillFxTable.csv |
| A01 애로우 블로우 | 3001004 | `shootobj/layerList/b1` | 8 | 480 | 120×44 | 있음 | 64142d933e854590a67af044f3d091fb | MSW팩 |  |
| A01 애로우 블로우 | 3001004 | `hit/0` | 6 | 360 | 220×148 | 있음 | 5677a0a0a6ae41f78411f2bae01b71f5 | A단계 업로드(최신 원본) |  |
| A02 애로우 봄 | 80004000 | `icon` | 1 | 0 | 32×32 | 있음 | 04f7ad2ee0ff4a63ba809ccc6d875d01 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| A02 애로우 봄 | 80004000 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A02 애로우 봄 | 80004000 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A02 애로우 봄 | 80004000 | `hit/0` | 9 | 740 | 250×227 | 있음 | 6ad3471f619940c8b243c2affbab1e9c | A단계 업로드(최신 원본) |  |
| A02 애로우 봄 | 80004000 | `hit/1` | 4 | 420 | 157×151 | 있음 | eed344cb43e146b1b1e46ef2d1386b10 | A단계 업로드(최신 원본) |  |
| A02 애로우 봄 | 80004000 | `ball` | 1 | 0 | 58×10 | 있음 | 2c46e9f6f1f7460d938c4538a9758d2b | A단계 업로드(최신 원본) |  |
| A02 애로우 봄 | 80004000 | `mob` | 3 | 300 | 66×18 | 있음 | ef7dc7c5719d409f8281dd6d2a4fe0ea | A단계 업로드(최신 원본) |  |
| A02 애로우 봄 | 80004000 | `afterimage/bow/shoot1/2` | 1 | 200 | 99×8 | 있음 | 658c7a7de3864bcdb6946bd8b1d007aa | A단계 업로드(최신 원본) |  |
| A04 피닉스 | 3111005 | `icon` | 1 | 0 | 32×32 | 있음 | e5fa220135234d369654a2652dd16cb2 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A04 피닉스 | 3111005 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 1eadf9cdcd6847ac8843d8bdef2f2641 | MSW팩 |  |
| A04 피닉스 | 3111005 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 1badf07daa884cd2b7185945f1dc3edd | MSW팩 |  |
| A04 피닉스 | 3111005 | `summon/summoned` | 14 | 1260 | 456×456 | 있음 | ba67e5de8ed44a60b104fe8131d4adfd | A단계 업로드(최신 원본) |  |
| A04 피닉스 | 3111005 | `summon/move` | 6 | 720 | 304×304 | 있음 | 5acca2e3f77842bbb4a257c81f3b799c | MSW팩 |  |
| A04 피닉스 | 3111005 | `summon/stand` | 6 | 720 | 304×304 | 있음 | 29faa744fc2e4d898e5f2cff770a0d4a | A단계 업로드(최신 원본) |  |
| A04 피닉스 | 3111005 | `summon/attack1` | 13 | 1170 | 504×360 | 있음 | 99dbdbeda2bf42fbb3f1eb99de96295b | A단계 업로드(최신 원본) |  |
| A04 피닉스 | 3111005 | `summon/die` | 12 | 720 | 428×380 | 있음 | 8b1dd7d5b5034b228ee752fc07bfcaf4 | A단계 업로드(최신 원본) |  |
| A04 피닉스 | 3111005 | `mob` | 3 | 300 | 66×18 | 있음 | 24a41e7c8ab9445589d9b637528b7a1c | MSW팩 | SkillActionTable.csv |
| A04 피닉스 | 3111005 | `hit/0` | 8 | 480 | 204×204 | 있음 | 2cf3e364df2d4b1594801519ebbd4d90 | A단계 업로드(최신 원본) |  |
| A05 애로우 플래터 | 3111013 | `icon` | 1 | 0 | 32×32 | 있음 | ccd80bd9d23041d0aabb76f6203841de | JobSkillTable.IconRUID | JobSkillTable.csv |
| A05 애로우 플래터 | 3111013 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | e13cb49ad8414a69a2294ad38124e010 | MSW팩 |  |
| A05 애로우 플래터 | 3111013 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 212a6d5875354f37a7ee23804bd58630 | MSW팩 |  |
| A05 애로우 플래터 | 3111013 | `prepare` | 21 | 1260 | 488×488 | 있음 | ce170a5f09c74a39ac98da5e4acd9f83 | A단계 업로드(최신 원본) |  |
| A05 애로우 플래터 | 3111013 | `keydown` | 8 | 480 | 320×308 | 있음 | e43b8087f4ec4a7ca20b77de9815c8c1 | A단계 업로드(최신 원본) |  |
| A05 애로우 플래터 | 3111013 | `keydownend` | 21 | 1260 | 488×488 | 있음 | 6362341775f04367b37a0970c50da470 | A단계 업로드(최신 원본) |  |
| A05 애로우 플래터 | 3111013 | `hit/0` | 10 | 600 | 248×256 | 있음 | 0c9b3cf300044efe935e30dca8933a62 | A단계 업로드(최신 원본) |  |
| A05 애로우 플래터 | 3111013 | `ball` | 8 | 480 | 184×40 | 있음 | e2a05bd4787543618ffcbbe719288ee8 | MSW팩 |  |
| A05 애로우 플래터 | 3111013 | `flipBall` | 8 | 0 | 184×40 | 있음 | e2110f1ac04d473b8b52a849edabbbcd | MSW팩 |  |
| A06 폭풍의 시 | 3121020 | `icon` | 1 | 0 | 32×32 | 있음 | 5d9a8488ba624e77933cc5de5afd4b68 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A06 폭풍의 시 | 3121020 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A06 폭풍의 시 | 3121020 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A06 폭풍의 시 | 3121020 | `prepare` | 9 | 540 | 368×416 | 있음 | 5ef7c6b8926845dba37ee78dbc4f2c3f | A단계 업로드(최신 원본) |  |
| A06 폭풍의 시 | 3121020 | `keydown` | 11 | 660 | 404×592 | 있음 | 4a07ae4cbb0b4665b20f87513f8e8a39 | V2 업로드(최신 원본) | SkillFxTable.csv |
| A06 폭풍의 시 | 3121020 | `keydownend` | 4 | 240 | 392×472 | 있음 | 766cd7adabcd4a7997834efc70805b75 | A단계 업로드(최신 원본) |  |
| A06 폭풍의 시 | 3121020 | `ball` | 9 | 630 | 136×64 | 있음 | 0e91274dbd0942438fff93d956cac983 | A단계 업로드(최신 원본) |  |
| A06 폭풍의 시 | 3121020 | `hit/0` | 3 | 270 | 272×180 | 있음 | 85a8a128024f407c932eac831379530b | V2 업로드(최신 원본) | SkillActionTable.csv |
| A07 애로우 일루전 | 3221014 | `icon` | 1 | 0 | 32×32 | 있음 | 333f9c5876124f14aa9a1ad80265a3f3 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| A07 애로우 일루전 | 3221014 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | b03cb4d2debe43018ac43fa5b794eb29 | MSW팩 |  |
| A07 애로우 일루전 | 3221014 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 9cd02a68ba3b4f0d96e2c75162bcc7a3 | MSW팩 |  |
| A07 애로우 일루전 | 3221014 | `effect` | 8 | 480 | 568×444 | 있음 | a348dfb74409448994bce01e6db63f2d | MSW팩 | SkillActionTable.csv |
| A07 애로우 일루전 | 3221014 | `summon/summoned` | 20 | 1200 | 692×576 | 있음 | 53dc8cde6cea40368b101db027255882 | A단계 업로드(최신 원본) |  |
| A07 애로우 일루전 | 3221014 | `summon/stand` | 16 | 960 | 484×252 | 있음 | 6ca9001e123446bdaf9ea022ced6bf8b | A단계 업로드(최신 원본) |  |
| A07 애로우 일루전 | 3221014 | `summon/die` | 9 | 540 | 588×576 | 있음 | 2878509d38ca4ac0a729e81e6b009197 | A단계 업로드(최신 원본) |  |
| A07 애로우 일루전 | 3221014 | `summon/hit` | 1 | 600 | 336×260 | 있음 | 47d50eefb1cf4466a23c7f7a6693cce9 | A단계 업로드(최신 원본) |  |
| A08 샤프 아이즈 | 3121002 | `icon` | 1 | 0 | 32×32 | 있음 | 1c4e8b596fc8492da118daaa619d3b77 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A08 샤프 아이즈 | 3121002 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A08 샤프 아이즈 | 3121002 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A08 샤프 아이즈 | 3121002 | `effect` | 21 | 1260 | 476×244 | 있음 | 46accb45634e453e8b9d4910034b42d3 | A단계 업로드(최신 원본) |  |
| A09 일루전 스텝 | 3120007 | `icon` | 1 | 0 | 32×32 | 있음 | 7084e10aa9044b3583296e7559c21393 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| A09 일루전 스텝 | 3120007 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | bfd4f088b8b04a01831f30cff127ed7c | MSW팩 |  |
| A09 일루전 스텝 | 3120007 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 5c436ad6e20645e0bbed86689bf340a4 | MSW팩 |  |
| A09 일루전 스텝 | 3120007 | `special` | 7 | 420 | 164×148 | 있음 | 655785b53ded41599b242fbe95b5fbed | A단계 업로드(최신 원본) |  |
| A10 애로우 레인 | 400031002 | `icon` | 1 | 0 | 32×32 | 있음 | 0c69cb8935ef4460a2457ec4c816c628 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A10 애로우 레인 | 400031002 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A10 애로우 레인 | 400031002 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A10 애로우 레인 | 400031002 | `effect` | 15 | 840 | 564×724 | 있음 | bf19efb4407448bb82ab28867869bcfe | V2 업로드(최신 원본) | SkillActionTable.csv |
| A10 애로우 레인 | 400031002 | `repeat` | 8 | 0 | 204×288 | 있음 | a86541aaad9346e1bfa8f878079ada0b | A단계 업로드(최신 원본) |  |
| A11 콘센트레이션 | 3110012 | `icon` | 1 | 0 | 32×32 | 있음 | 6c807cb9a18141e2b54d46394a3a3331 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| A11 콘센트레이션 | 3110012 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 537d2879e8ff4c8ca055c26f94da039f | MSW팩 |  |
| A11 콘센트레이션 | 3110012 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | eb13702ee0e44179b4f904062cd122e7 | MSW팩 |  |
| A11 콘센트레이션 | 3110012 | `effect` | 8 | 720 | 135×130 | 있음 | 34e107cd274947b18411c84e09df2edd | MSW팩 | SkillActionTable.csv |
| A11 콘센트레이션 | 3110012 | `repeat` | 6 | 540 | 92×47 | 있음 | e9561662fc424e5e9ce28a52e7128d7b | MSW팩 |  |
| A11 콘센트레이션 | 3110012 | `special` | 11 | 990 | 219×205 | 있음 | 9e494defb6034db89c66ab338b73561b | MSW팩 |  |
| A11 콘센트레이션 | 3110012 | `number*/*` | 11 | 0 | 32×32 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| A12 퀴버 풀버스트 | 400031028 | `icon` | 1 | 0 | 32×32 | 있음 | f1439dd7379045eaac836017985c20f5 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A12 퀴버 풀버스트 | 400031028 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 271b783220c14d0fa8fc911bb1b15eb2 | MSW팩 |  |
| A12 퀴버 풀버스트 | 400031028 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 366192671ba545119017848c724c61cb | MSW팩 |  |
| A12 퀴버 풀버스트 | 400031028 | `effect0` | 16 | 870 | 512×508 | 있음 | d95cfc92eacb4e5b99c4463a07463cde | MSW팩 |  |
| A12 퀴버 풀버스트 | 400031028 | `effect` | 17 | 930 | 492×712 | 있음 | 91c7035aff5146e3bdd97c2302b07275 | MSW팩 | SkillActionTable.csv |
| A12 퀴버 풀버스트 | 400031028 | `number*/*` | 30 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| A13 가이디드 애로우 | 400031000 | `icon` | 1 | 0 | 32×32 | 있음 | 6d20c4d30dfe4d8f9bf37965445f3ceb | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| A13 가이디드 애로우 | 400031000 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 2fcf16b320d848e0ae1dbfd9d61b364a | MSW팩 |  |
| A13 가이디드 애로우 | 400031000 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | d6c7144771f84aa9a73bba0538b26cb7 | MSW팩 |  |
| A13 가이디드 애로우 | 400031000 | `effect` | 12 | 1080 | 140×112 | 있음 | fc9500a0286543c9a863d19504e9d2df | MSW팩 | SkillActionTable.csv |
| A13 가이디드 애로우 | 400031000 | `effect0` | 15 | 1350 | 472×332 | 있음 | 8072ac47976349139bdc784de88b992a | MSW팩 |  |
| A13 가이디드 애로우 | 400031000 | `effect1` | 12 | 0 | 140×112 | 있음 | 0c7897b8a741472d9b2cc8c25aca6f38 | A단계 업로드(최신 원본) |  |
| A13 가이디드 애로우 | 400031000 | `effect2` | 15 | 0 | 472×332 | 있음 | f70cda3fc470495ca8a3fff45a720d72 | A단계 업로드(최신 원본) |  |
| A13 가이디드 애로우 | 400031000 | `effect3` | 12 | 0 | 140×112 | 있음 | 8a6681e66690452ca545376c83ae881e | A단계 업로드(최신 원본) |  |
| A13 가이디드 애로우 | 400031000 | `effect4` | 15 | 0 | 472×332 | 있음 | ff3c51dca1c743838d9def614aeb4e34 | A단계 업로드(최신 원본) |  |
| A13 가이디드 애로우 | 400031000 | `effect5` | 12 | 0 | 140×112 | 있음 | 4764f1b9c37b46a9b3b53d0248bf7c64 | A단계 업로드(최신 원본) |  |
| A13 가이디드 애로우 | 400031000 | `effect6` | 15 | 0 | 472×332 | 있음 | fa17e742a1ea44ed822d9e67fa92a858 | A단계 업로드(최신 원본) |  |
| A13 가이디드 애로우 | 400031000 | `hit/0` | 6 | 540 | 207×201 | 있음 | 3fa8beee3cee4cadac0c37c2817b4d15 | MSW팩 | SkillActionTable.csv |
| A13 가이디드 애로우 | 400031000 | `hit/1` | 6 | 540 | 208×204 | 있음 | 4aeb6f340e0b4183bbce35b8264f7134 | A단계 업로드(최신 원본) |  |
| A13 가이디드 애로우 | 400031000 | `hit/2` | 6 | 540 | 208×204 | 있음 | 071266df7c8e4dd082f4f5e2685336fe | A단계 업로드(최신 원본) |  |
| A13 가이디드 애로우 | 400031000 | `hit/3` | 6 | 540 | 208×204 | 있음 | 3877929512f84d12816740fe76835674 | A단계 업로드(최신 원본) |  |
| A14 실루엣 미라주 | 400031053 | `icon` | 1 | 0 | 32×32 | 있음 | e01f636da26541ba89ece92882ebdfde | JobSkillTable.IconRUID | JobSkillTable.csv |
| A14 실루엣 미라주 | 400031053 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | c8f938b0aa62418bada91f9b7372a86c | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 6b2e93a9237041dabdc7fd46b4129630 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `effect` | 13 | 780 | 484×556 | 있음 | ef918426c94b4fdabcb296664d5381d6 | MSW팩 | SkillActionTable.csv |
| A14 실루엣 미라주 | 400031053 | `special/walk1` | 4 | 0 | 69×94 | 있음 | f05497c7c4d7409d9163e38d3bd4a2a0 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/walk2` | 4 | 0 | 69×94 | 있음 | 084e3125f70a4041a15c2d6ff8a1737e | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/stand1` | 3 | 0 | 68×95 | 있음 | c9e19cf1b68a40dcabe353e2994064a7 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/stand2` | 3 | 0 | 68×95 | 있음 | 78710d4ff60849e78744e7e90e2965d0 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/alert` | 3 | 0 | 68×93 | 있음 | c8e3b93f20b14491af8e926536597923 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingO1` | 3 | 0 | 90×93 | 있음 | be228f6357b14b2784d6a1d38ee88de3 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingO2` | 3 | 0 | 76×94 | 있음 | a1d119cbd194481db1fe7f8bf6e88964 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingO3` | 3 | 0 | 80×90 | 있음 | 86ace61f954f47faace1a852cc883cb1 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingOF` | 4 | 0 | 90×95 | 있음 | e6800f5afd2449bab7ac8abb26ed2082 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingT1` | 3 | 0 | 90×94 | 있음 | 963b5311e90e463d9fc874ee6e6966e7 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingT2` | 3 | 0 | 91×92 | 있음 | f5ac36a3b5fd4c118df0d6560be4afff | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingT3` | 3 | 0 | 83×92 | 있음 | 163d8fd4be9344ab85f25cdfd5fa220f | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingTF` | 4 | 0 | 91×95 | 있음 | daf4a6442a3f487283217aa885dc2d25 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingP1` | 3 | 0 | 90×94 | 있음 | 216d939d33fe4893b151ddfcb258e81a | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingP2` | 3 | 0 | 91×94 | 있음 | ab0bdb34ed574d478f4a0176cc762c53 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/swingPF` | 4 | 0 | 91×104 | 있음 | 0664d7c6a16743c8b6d351fa61d20dea | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/stabO1` | 2 | 0 | 86×91 | 있음 | d1f7b649e4804274ac831da9085f8468 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/stabO2` | 2 | 0 | 89×94 | 있음 | 239f6a0abd43416fbc6377516f623489 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/stabOF` | 3 | 0 | 91×92 | 있음 | bdba6d530e144b359a129d51f75a6cb4 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/stabT1` | 3 | 0 | 88×91 | 있음 | b44191c9f8504c34ab449ea96729dea3 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/stabT2` | 3 | 0 | 91×91 | 있음 | 4b7f355699f444a093e839e37dd9f3c7 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/stabTF` | 4 | 0 | 88×104 | 있음 | 77aa0419b66e4a9e80191b01aaa8d59a | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/shoot1` | 3 | 0 | 72×94 | 있음 | dd7be48b1cda47a5950112ae55545c3b | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/shoot2` | 5 | 0 | 68×93 | 있음 | 4a732631254d4f6bac8eb499cdf049f2 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/shootF` | 3 | 0 | 76×94 | 있음 | ce9fafb271ee4a2982977c7af875da2a | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/proneStab` | 2 | 0 | 85×66 | 있음 | bf6a74f696ab4a78be7bc1fcccecf9a5 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/prone` | 1 | 0 | 85×66 | 있음 | c6c6b67f6c0a44d6adeb9686377443cf | A단계 업로드(최신 원본) |  |
| A14 실루엣 미라주 | 400031053 | `special/heal` | 3 | 0 | 69×94 | 있음 | e4c3a508e40c488d9a323a0d04f27428 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/fly` | 2 | 0 | 72×99 | 있음 | 34a0e83265ed419db45ecd27bd206e48 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/jump` | 1 | 0 | 75×92 | 있음 | 8009a41687594cf7a351055bd7f54511 | A단계 업로드(최신 원본) |  |
| A14 실루엣 미라주 | 400031053 | `special/sit` | 1 | 0 | 68×88 | 있음 | 2b9529593e414f328e2fa624c03a9c0d | A단계 업로드(최신 원본) |  |
| A14 실루엣 미라주 | 400031053 | `special/ladder` | 2 | 0 | 68×93 | 있음 | f836d85254294b379736459ac8ab26f4 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/rope` | 2 | 0 | 69×91 | 있음 | ae2ce280c72b4457883c6519fa5afa2e | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special/dead` | 3 | 240 | 68×95 | 있음 | 252bd931bd5643f5b6ede5a9f84b11e5 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special2` | 30 | 1800 | 572×636 | 있음 | 550295ea6c5f4e2abe1ae3397df5ad37 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `special3` | 16 | 960 | 272×420 | 있음 | 319fb4d2d4c3476283109c23cc2b3600 | MSW팩 |  |
| A14 실루엣 미라주 | 400031053 | `number*/*` | 30 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| A15 잔영의 시 | 400031020 | `icon` | 1 | 0 | 32×32 | 있음 | a54a44aadf0b4525b20ba6603cfa1d55 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| A15 잔영의 시 | 400031020 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | b7154faebe654fff9c70b91881fa1f98 | MSW팩 |  |
| A15 잔영의 시 | 400031020 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | ea8bf0a06db44a28813f19244aaa300d | MSW팩 |  |
| A15 잔영의 시 | 400031020 | `effect` | 16 | 1440 | 528×472 | 있음 | 734670c1a7b046558bb8509ed4e3dec6 | MSW팩 | SkillActionTable.csv |
| A15 잔영의 시 | 400031020 | `repeat` | 9(+빈 1) | 1080 | 592×296 | 있음 | 8e2288bc49b74caeac2d205a418af2b7 | MSW팩 | JobCombat.mlua |
| A15 잔영의 시 | 400031020 | `special1` | 9 | 810 | 528×472 | 있음 | dc83ab5dc48b4ee69b676cbdc63dff46 | MSW팩 |  |
| A15 잔영의 시 | 400031020 | `special` | 7 | 420 | 468×548 | 있음 | c149c5361321412aa610c86a12f67b28 | MSW팩 |  |
| A15 잔영의 시 | 400031020 | `hit/0` | 6 | 540 | 220×156 | 있음 | ae5c25ef58eb44f1b2c8ce497c7d96b8 | MSW팩 | SkillActionTable.csv |
| A20 바람의 시 | 3101005 | `icon` | 1 | 0 | 32×32 | 있음 | 9b3b7350e74f4b93b7317c8c542cdb98 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A20 바람의 시 | 3101005 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | bbb0ac7a254d47dcb2cfc2f0086d2761 | MSW팩 |  |
| A20 바람의 시 | 3101005 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | ba825905f05a458b958fe55f20f51438 | MSW팩 |  |
| A20 바람의 시 | 3101005 | `effect` | 13 | 1170 | 436×252 | 있음 | 01f39ee5971246ed8306bc471d44a1fd | SkillFxTable | SkillFxTable.csv |
| A20 바람의 시 | 3101005 | `hit/0` | 6 | 360 | 300×164 | 있음 | aca37715f7bc46f79a1997c0602443c0 | A단계 업로드(최신 원본) |  |
| A20 바람의 시 | 3101005 | `hit/1` | 6 | 360 | 300×164 | 있음 | b07ed4e7815d4a4eb77f94aee37cd187 | A단계 업로드(최신 원본) |  |
| A20 바람의 시 | 3101005 | `hit/2` | 6 | 360 | 300×164 | 있음 | 43b0698875a348229caaf9221a8c8b3a | MSW팩 | SkillActionTable.csv |
| A20 바람의 시 | 3101005 | `hit/3` | 6 | 360 | 300×164 | 있음 | f248abbd97704ad88d1e211b808533a4 | MSW팩 | SkillActionTable.csv |
| A20 바람의 시 | 3101005 | `hit/4` | 6 | 360 | 300×164 | 있음 | c8967beeb4804ed7adfff261ee7b3d44 | MSW팩 | SkillActionTable.csv |
| A20 바람의 시 | 3101005 | `hit/5` | 6 | 360 | 300×164 | 있음 | c3a3cc7a2c624c92aff148b9cb984c2b | MSW팩 | SkillActionTable.csv |
| A20 바람의 시 | 3101005 | `hit/6` | 6 | 360 | 300×164 | 있음 | faf40512e21f432ca0dea080f9261a13 | MSW팩 | SkillActionTable.csv |
| A21 퀴버 카트리지 | 3101009 | `icon` | 1 | 0 | 32×32 | 있음 | 3860f76f6a194780b40ce92eaa419791 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A21 퀴버 카트리지 | 3101009 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | c191c7720a7a4931960846647b4dbb31 | MSW팩 |  |
| A21 퀴버 카트리지 | 3101009 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | f2088d094812435aafdab78380e17fd3 | MSW팩 |  |
| A21 퀴버 카트리지 | 3101009 | `mode/0` | 16 | 960 | 504×340 | 있음 | 79f0734b480e470792cf90d2aa18af2e | A단계 업로드(최신 원본) |  |
| A21 퀴버 카트리지 | 3101009 | `mode/1` | 16 | 960 | 504×340 | 있음 | 5325efefa07e4fbca602fbc44ae69a66 | A단계 업로드(최신 원본) |  |
| A21 퀴버 카트리지 | 3101009 | `number*/*` | 2 | 0 | 32×32 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| A22 플레시 미라주 | 3111015 | `icon` | 1 | 0 | 32×32 | 있음 | d6ae42a499ef4317aa4ea44ec2586b61 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A22 플레시 미라주 | 3111015 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 764f0902e51048549dcbaf59b782639a | MSW팩 |  |
| A22 플레시 미라주 | 3111015 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 8445840144054525aed7a3a6b6a31f6c | MSW팩 |  |
| A22 플레시 미라주 | 3111015 | `effect` | 14 | 840 | 248×256 | 있음 | 1b9049048a3a4a5ebd211f6d768df34d | MSW팩 |  |
| A22 플레시 미라주 | 3111015 | `special` | 20 | 1200 | 396×284 | 있음 | 58e110e55e704554b86208eec56e497f | MSW팩 |  |
| A22 플레시 미라주 | 3111015 | `special1` | 20 | 1200 | 396×288 | 있음 | 14d3e86834544c05b2881c9a136d7f4e | MSW팩 |  |
| A22 플레시 미라주 | 3111015 | `special2` | 20 | 1200 | 444×356 | 있음 | a362e93cdda441b4b7a4844445b0342a | MSW팩 |  |
| A22 플레시 미라주 | 3111015 | `special3` | 20 | 1200 | 420×344 | 있음 | 61da7c93b73945baa2ab8223c559e246 | MSW팩 |  |
| A22 플레시 미라주 | 3111015 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| A23 언카운터블 애로우 | 3121015 | `icon` | 1 | 0 | 32×32 | 있음 | 4fd8f2ef4bb34cf899f23c08307ccbd5 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A23 언카운터블 애로우 | 3121015 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 244c81f1750747549a5fdaa87f4e3d04 | MSW팩 |  |
| A23 언카운터블 애로우 | 3121015 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 9737d15aa69e438fb6ef7a60b7224294 | MSW팩 |  |
| A23 언카운터블 애로우 | 3121015 | `effect` | 15 | 900 | 836×460 | 있음 | 1619de5b3a35412689651f3aae9938c0 | A단계 업로드(최신 원본) |  |
| A23 언카운터블 애로우 | 3121015 | `effect1` | 15(+빈 1) | 900 | 420×316 | 있음 | f2b619e7acc64ce699fa12af6d679b1e | MSW팩 |  |
| A23 언카운터블 애로우 | 3121015 | `effect0` | 14(+빈 1) | 840 | 236×448 | 있음 | 8350676e7e224b07954df45cc176e891 | MSW팩 |  |
| A23 언카운터블 애로우 | 3121015 | `hit/0` | 6 | 360 | 296×196 | 있음 | 23dccfca001346da903f8ab7d5528e66 | A단계 업로드(최신 원본) |  |
| A24 윈드 오브 프레이 | 3121052 | `icon` | 1 | 0 | 32×32 | 있음 | 2646e3b54ee846b4b97ca66f3b9daf7c | JobSkillTable.IconRUID | JobSkillTable.csv |
| A24 윈드 오브 프레이 | 3121052 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 0c7429594f59465da53d31def2b1c566 | MSW팩 |  |
| A24 윈드 오브 프레이 | 3121052 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | b79aeb917eab41039807b800d6a25486 | MSW팩 |  |
| A24 윈드 오브 프레이 | 3121052 | `effect0` | 20(+빈 1) | 1680 | 1024×832 | 있음 | ef0f9d068b8745e1b19f847629f8e50d | SkillFxTable | SkillFxTable.csv |
| A24 윈드 오브 프레이 | 3121052 | `effect` | 9 | 540 | 676×504 | 있음 | d6459d1f81af4bf8804d5cfb2ededa95 | SkillFxTable | SkillFxTable.csv |
| A24 윈드 오브 프레이 | 3121052 | `mob` | 6 | 540 | 96×92 | 있음 | 65bfd1536f604f1588132fc9e0457e56 | MSW팩 | SkillActionTable.csv |
| A24 윈드 오브 프레이 | 3121052 | `hit/0` | 9 | 810 | 236×228 | 있음 | 7c06df24b70c408cbb80acaa8f65dcf0 | A단계 업로드(최신 원본) |  |
| A25 폭풍의 시 VI | 3141000 | `icon` | 1 | 0 | 32×32 | 있음 | a9bd64f0c8bf4deb9e8049f2460fde8b | JobSkillTable.IconRUID | JobSkillTable.csv |
| A25 폭풍의 시 VI | 3141000 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 3df1662a29414d50a2d0560f0a157fde | MSW팩 |  |
| A25 폭풍의 시 VI | 3141000 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 12ba5f3c373b4f85a2d6ab0f8aa4a439 | MSW팩 |  |
| A25 폭풍의 시 VI | 3141000 | `prepare` | 9 | 540 | 520×416 | 있음 | d989125a9c5b4c3e908392044164dc35 | MSW팩 |  |
| A25 폭풍의 시 VI | 3141000 | `keydown` | 16 | 960 | 636×444 | 있음 | 3d659525e3b3485e9b808d73229d39cc | MSW팩 |  |
| A25 폭풍의 시 VI | 3141000 | `keydownend` | 3 | 180 | 360×440 | 있음 | 9191191d1602466981ecfc80727baf6c | MSW팩 |  |
| A25 폭풍의 시 VI | 3141000 | `ball` | 6 | 360 | 224×32 | 있음 | 574a2f0fbe124b81aa24c534726d6956 | MSW팩 |  |
| A25 폭풍의 시 VI | 3141000 | `hit/0` | 8 | 480 | 260×148 | 있음 | 9b958d5cd4454585b3580ccd959428af | MSW팩 |  |
| A25 폭풍의 시 VI | 3141000 | `hit/1` | 8 | 480 | 280×160 | 있음 | 562012b09369455d99e6f6040db60b1d | MSW팩 |  |
| A25 폭풍의 시 VI | 3141000 | `number*/*` | 99 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| A26 엑스트라 퀴버 카트리지 | 3141009 | `icon` | 1 | 0 | 32×32 | 있음 | d42908e9de51451d85fa9b61bf5ab425 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A26 엑스트라 퀴버 카트리지 | 3141009 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A26 엑스트라 퀴버 카트리지 | 3141009 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A26 엑스트라 퀴버 카트리지 | 3141009 | `effect` | 13 | 780 | 284×292 | 있음 | b8064e8b212a4ed0bfd6feafaf5d72f2 | A단계 업로드(최신 원본) |  |
| A26 엑스트라 퀴버 카트리지 | 3141009 | `effect0` | 13 | 780 | 348×292 | 있음 | 5d2ab3357b6a412d8df310466dd45620 | A단계 업로드(최신 원본) |  |
| A26 엑스트라 퀴버 카트리지 | 3141009 | `number*/*` | 120 | 0 | 13×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| A27 언카운터블 애로우 VI | 3141002 | `icon` | 1 | 0 | 32×32 | 있음 | 186022bb7cba42dbb67909d97ed7f597 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A27 언카운터블 애로우 VI | 3141002 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 3af53543ec314f87ab13c5e0af263c40 | MSW팩 |  |
| A27 언카운터블 애로우 VI | 3141002 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | e40b9b55cdb6402ea9a252bff227e50c | MSW팩 |  |
| A27 언카운터블 애로우 VI | 3141002 | `effect` | 15 | 900 | 840×596 | 있음 | e1c03582e2d64d19b106582313ee9218 | MSW팩 |  |
| A27 언카운터블 애로우 VI | 3141002 | `hit/0` | 8 | 480 | 280×244 | 있음 | 3cdf7b122eca48e5bb0b406adabf4ea9 | MSW팩 |  |
| A28 윈드 오브 프레이 VI | 3141015 | `icon` | 1 | 0 | 32×32 | 있음 | beb903a1b6814fd7a4eeba68e838a895 | JobSkillTable.IconRUID | JobSkillTable.csv |
| A28 윈드 오브 프레이 VI | 3141015 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A28 윈드 오브 프레이 VI | 3141015 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A28 윈드 오브 프레이 VI | 3141015 | `effect` | 28 | 1680 | 1120×896 | 있음 | b8519d0a72804f3d8932f425f20b3e98 | A단계 업로드(최신 원본) |  |
| A28 윈드 오브 프레이 VI | 3141015 | `mob` | 6 | 540 | 120×112 | 있음 | 3d2ffd7590ac44e8a6b4e2a55e68f332 | A단계 업로드(최신 원본) |  |
| A28 윈드 오브 프레이 VI | 3141015 | `hit/0` | 8 | 720 | 260×228 | 있음 | 43e55f6c96a44afdafc86f03c0cfa9d3 | A단계 업로드(최신 원본) |  |
| A29 어센던트 셰이드 | 3141500 | `icon` | 1 | 0 | 32×32 | 있음 | af9e9c70019e4f3b89aea442da24b87b | JobSkillTable.IconRUID | JobSkillTable.csv |
| A29 어센던트 셰이드 | 3141500 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 1d15cd67ddf64b24b71e4aa55ea2380c | MSW팩 |  |
| A29 어센던트 셰이드 | 3141500 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 0b7ea924369b484397f1ae4b9d76bae7 | MSW팩 |  |
| A29 어센던트 셰이드 | 3141500 | `hit/0` | 8 | 480 | 220×328 | 있음 | ccfddd8d1c4e408592580cba5a5f6d43 | MSW팩 |  |
| A30 닷지 | 3110007 | `icon` | 1 | 0 | 32×32 | 있음 | 0bcda556f8d74be5bfb9631996d757fb | JobSkillTable.IconRUID | JobSkillTable.csv |
| A30 닷지 | 3110007 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| A30 닷지 | 3110007 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |

## Viper

| 스킬 | 원본 | 노드 | 프레임 | 합계ms | 최대 크기 | 상태 | RUID | 출처 | 사용처 |
|---|---|---|---|---|---|---|---|---|---|
| V01 써머솔트 킥 | 5001002 | `icon` | 1 | 0 | 32×32 | 있음 | 4abfd60548c84475882e3701bb9df9bd | JobSkillTable.IconRUID | JobSkillTable.csv |
| V01 써머솔트 킥 | 5001002 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V01 써머솔트 킥 | 5001002 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V01 써머솔트 킥 | 5001002 | `effect` | 8(+빈 1) | 690 | 304×296 | 있음 | 61e9337876994d28a9085ee27468be8a | V2 업로드(최신 원본) | SkillFxTable.csv |
| V01 써머솔트 킥 | 5001002 | `hit/0` | 6 | 540 | 136×116 | 있음 | a51e9ec5a5dc4ad291538d92477e3330 | V2 업로드(최신 원본) | SkillActionTable.csv |
| V02 백 스핀 블로우 | 5111002 | `icon` | 1 | 0 | 32×32 | 있음 | d6b6b0bed15c4e41aae492922f2edfe7 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V02 백 스핀 블로우 | 5111002 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V02 백 스핀 블로우 | 5111002 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V02 백 스핀 블로우 | 5111002 | `mob` | 3 | 300 | 66×18 | 있음 | 4faa86a8987b45889f09638bd567b3ab | A단계 업로드(최신 원본) |  |
| V02 백 스핀 블로우 | 5111002 | `effect` | 15 | 870 | 684×336 | 있음 | 365c42a07048407bab7fd352bfb5a079 | V2 업로드(최신 원본) | SkillFxTable.csv |
| V02 백 스핀 블로우 | 5111002 | `effect0` | 3 | 150 | 184×188 | 있음 | 3a47c825914149b48eb4cfc3bb767f1c | A단계 업로드(최신 원본) |  |
| V02 백 스핀 블로우 | 5111002 | `hit/0` | 6 | 360 | 296×180 | 있음 | a6a43e982b864540a57ffa81daeaeae9 | V2 업로드(최신 원본) | SkillActionTable.csv |
| V03 스크류 펀치 | 5111009 | `icon` | 1 | 0 | 32×32 | 있음 | 0044bcfcb8574396a50864e622045141 | JobSkillTable.IconRUID | JobSkillTable.csv |
| V03 스크류 펀치 | 5111009 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V03 스크류 펀치 | 5111009 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V03 스크류 펀치 | 5111009 | `effect` | 11 | 810 | 680×220 | 있음 | 0cb4c8aec53d4c91a304ed7e111e2b14 | V2 업로드(최신 원본) | SkillFxTable.csv |
| V03 스크류 펀치 | 5111009 | `hit/0` | 9 | 540 | 256×244 | 있음 | 9db863326cf1409293164a876f65b296 | V2 업로드(최신 원본) | SkillActionTable.csv |
| V04 에너지 버스트 | 400051011 | `icon` | 1 | 0 | 32×32 | 있음 | e22e5f4a9ac44089b63d3e1bbb170ff9 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V04 에너지 버스트 | 400051011 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 895ffdff550c4978b3e514d4b24f8991 | MSW팩 |  |
| V04 에너지 버스트 | 400051011 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 4c3d5e9d6b164c64b12ced2247751499 | MSW팩 |  |
| V04 에너지 버스트 | 400051011 | `hit/0` | 11 | 660 | 352×348 | 있음 | 6b91d5ba280147b9a9f42a9250687916 | A단계 업로드(최신 원본) |  |
| V04 에너지 버스트 | 400051011 | `screen` | 34 | 2040 | 2308×1296 | 있음 | 983db8cc1d4249309d4d56984d48b37b | A단계 업로드(최신 원본) |  |
| V04 에너지 버스트 | 400051011 | `effect` | 3 | 180 | 140×112 | 있음 | f39266943b9d45ab91918e1b3428f8f7 | A단계 업로드(최신 원본) |  |
| V04 에너지 버스트 | 400051011 | `special` | 12 | 720 | 140×112 | 있음 | ad34ed84b55549e7bd45ae8fe5f984db | MSW팩 |  |
| V04 에너지 버스트 | 400051011 | `end` | 13 | 780 | 284×288 | 있음 | 68b5836f35c141b7ad3658aa529cc676 | MSW팩 |  |
| V07 데몰리션 | 151120009 | `icon` | 1 | 0 | 32×32 | 있음 | d8c5e12e2a6640bfa9aa6652ca79660b | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V07 데몰리션 | 151120009 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 6cb29dca87a74fd489f2cfeae3e195a8 | MSW팩 |  |
| V07 데몰리션 | 151120009 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 90ed3ec9823a4f3db81adf988d0d64dc | MSW팩 |  |
| V08 타임 리프 | 5121010 | `icon` | 1 | 0 | 32×32 | 있음 | f2e6bfcca3bb48a59097287c3d0f1abe | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V08 타임 리프 | 5121010 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 5bc4ea8fd9f74acf97341460743bee62 | MSW팩 |  |
| V08 타임 리프 | 5121010 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | f20ecc4fb0454423b19a961f112f8c0c | MSW팩 |  |
| V08 타임 리프 | 5121010 | `effect` | 16 | 1440 | 228×224 | 있음 | 280d255d900646b180a302ed10979568 | MSW팩 | SkillActionTable.csv |
| V08 타임 리프 | 5121010 | `affected` | 16 | 1440 | 136×124 | 있음 | 02b4fdac5faf4747a5235cef84c5e1e2 | A단계 업로드(최신 원본) |  |
| V09 언위어링 넥타 | 5221054 | `icon` | 1 | 0 | 32×32 | 있음 | f2d46ff3a9534b8cb8dcff449c7c1c0e | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V09 언위어링 넥타 | 5221054 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | c7f7e1a41522433aa83be21fc3ba0739 | MSW팩 |  |
| V09 언위어링 넥타 | 5221054 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 8cb314ba8ad7423b850de2953d7afe69 | MSW팩 |  |
| V09 언위어링 넥타 | 5221054 | `effect` | 20 | 1200 | 580×396 | 있음 | f01a5a9bf2cc44ce8c866c99319ed970 | A단계 업로드(최신 원본) |  |
| V09 언위어링 넥타 | 5221054 | `effect0` | 20 | 1200 | 452×472 | 있음 | 29e5029d46114119a6ac6f3ebdd1b99f | A단계 업로드(최신 원본) |  |
| V10 스티뮬레이트 | 5121054 | `icon` | 1 | 0 | 32×32 | 있음 | 804b3bccbb5047bdbf729c7c6747b072 | JobSkillTable.IconRUID | JobSkillTable.csv |
| V10 스티뮬레이트 | 5121054 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | abc243b4674e4c20ad47b5103fe6998c | MSW팩 |  |
| V10 스티뮬레이트 | 5121054 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 5ca549fb8bca4a69acddc15000fbdd99 | MSW팩 |  |
| V10 스티뮬레이트 | 5121054 | `effect` | 22 | 1470 | 512×476 | 있음 | 7ec8ab3f1d4e4790a5c487fb8642d813 | A단계 업로드(최신 원본) |  |
| V11 가드 크러시 | 5120014 | `icon` | 1 | 0 | 32×32 | 있음 | a793f95470904f488ea85cd7779e1f9a | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V11 가드 크러시 | 5120014 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | b28058e366624ed0beb099fb67831526 | MSW팩 |  |
| V11 가드 크러시 | 5120014 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | d74b192f1bc74711b0155fe7cc085b43 | MSW팩 |  |
| V12 하울링 피스트 | 400051070 | `icon` | 1 | 0 | 32×32 | 있음 | 70632648fdc3445584bd53556873aa1c | JobSkillTable.IconRUID | JobSkillTable.csv |
| V12 하울링 피스트 | 400051070 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 7a55593f61014a449bfba44d57231f43 | MSW팩 |  |
| V12 하울링 피스트 | 400051070 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 553a27cafd554461b5bc746fc616db60 | MSW팩 |  |
| V12 하울링 피스트 | 400051070 | `prepare` | 6 | 360 | 808×652 | 있음 | 8fd569fa5448457ba1ab64a796cf77c5 | SkillFxTable | SkillFxTable.csv |
| V12 하울링 피스트 | 400051070 | `prepare0` | 6 | 360 | 276×128 | 있음 | b069bccf00a644f8b23b4a2713bee1fe | MSW팩 |  |
| V12 하울링 피스트 | 400051070 | `keydown` | 26 | 1560 | 816×652 | 있음 | 244c7c7a48d64cb78188028aef865241 | SkillFxTable | SkillFxTable.csv |
| V12 하울링 피스트 | 400051070 | `keydown0` | 26 | 1560 | 280×136 | 있음 | 62a03af2c8a749338c6a8b711b2be7cf | MSW팩 |  |
| V12 하울링 피스트 | 400051070 | `hit/0` | 7 | 210 | 236×224 | 있음 | 9ed6e9f8dcbb4bf29408764ec06e5aef | MSW팩 | SkillActionTable.csv |
| V13 서펜트 스크류 | 400051015 | `icon` | 1 | 0 | 32×32 | 있음 | a1786ec417b642bcab7e6320286b3cba | JobSkillTable.IconRUID | JobSkillTable.csv |
| V13 서펜트 스크류 | 400051015 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 0a1fe07c8a1d415488f51664714f3d5e | MSW팩 |  |
| V13 서펜트 스크류 | 400051015 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 628758dbee61489b818cd9bf96f0a323 | MSW팩 |  |
| V13 서펜트 스크류 | 400051015 | `hit/0` | 7 | 630 | 240×276 | 있음 | dc25141841b84bfb8801b0b5f4a62c08 | MSW팩 |  |
| V13 서펜트 스크류 | 400051015 | `end` | 16 | 0 | 600×188 | 있음 | c62e214c2864454d94a464b51c880f0b | MSW팩 |  |
| V13 서펜트 스크류 | 400051015 | `special` | 11 | 960 | 652×192 | 있음 | 394ad370fef548dba09407a5e4d71da9 | MSW팩 |  |
| V13 서펜트 스크류 | 400051015 | `effect` | 21 | 1620 | 676×236 | 있음 | 61c3910f4eb7412097a40f53173c8b70 | MSW팩 |  |
| V13 서펜트 스크류 | 400051015 | `end0` | 13 | 0 | 468×148 | 있음 | f6ccf032a6da4a59a3ff89051a6b75ea | MSW팩 |  |
| V13 서펜트 스크류 | 400051015 | `special0` | 11 | 960 | 468×148 | 있음 | 8fe263a5879b4d8c8460cc17cfef3f21 | MSW팩 |  |
| V13 서펜트 스크류 | 400051015 | `effect0` | 13(+빈 1) | 1620 | 468×148 | 있음 | 20f2f3cacd1d43e2bd8cffa3c7f49535 | MSW팩 |  |
| V14 퓨리어스 차지 | 400051042 | `icon` | 1 | 0 | 32×32 | 있음 | eeeb4eabaf2f43eab8226214dd3497d0 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V14 퓨리어스 차지 | 400051042 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 76330023a0824314a1d41e73a26f24d3 | MSW팩 |  |
| V14 퓨리어스 차지 | 400051042 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 30989018a29a4561814dccedcc17d4de | MSW팩 |  |
| V14 퓨리어스 차지 | 400051042 | `effect` | 14 | 180 | 868×520 | 있음 | 6c91048a9f6b4a98b653fc44a36cbbc7 | SkillFxTable | SkillFxTable.csv |
| V14 퓨리어스 차지 | 400051042 | `hit/0` | 9 | 0 | 284×276 | 있음 | 8591cf158a3c452a8874de34c46b2204 | MSW팩 | SkillActionTable.csv |
| V15 리버레이트 넵투누스 | 5141500 | `icon` | 1 | 0 | 32×32 | 있음 | f2835a108aad4c1491fdfc80d87a183c | JobSkillTable.IconRUID | JobSkillTable.csv |
| V15 리버레이트 넵투누스 | 5141500 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 3d90208072b6463d93a0c26825a4e3a9 | MSW팩 |  |
| V15 리버레이트 넵투누스 | 5141500 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | a1b7c21bc2e5452a85ac29fff0e20819 | MSW팩 |  |
| V15 리버레이트 넵투누스 | 5141500 | `hit/0` | 8 | 720 | 264×220 | 있음 | a1a33109d5ab42f19fe63706feb9539f | MSW팩 | SkillActionTable.csv |
| V20 쇼크 웨이브 | 5101012 | `icon` | 1 | 0 | 32×32 | 있음 | 35874b318a274653a2e9d27e5d798aca | JobSkillTable.IconRUID | JobSkillTable.csv |
| V20 쇼크 웨이브 | 5101012 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V20 쇼크 웨이브 | 5101012 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V20 쇼크 웨이브 | 5101012 | `effect` | 16(+빈 1) | 930 | 536×252 | 있음 | 6b668bfff773434e9ff8b28a2092410a | V2 업로드(최신 원본) | SkillFxTable.csv |
| V20 쇼크 웨이브 | 5101012 | `effect0` | 14(+빈 1) | 900 | 388×256 | 있음 | f1d67d01e386451fb86c9f8ac0c26189 | A단계 업로드(최신 원본) |  |
| V20 쇼크 웨이브 | 5101012 | `hit/0` | 7 | 420 | 180×184 | 있음 | 16da7466375b4d7f95c868437758aa17 | V2 업로드(최신 원본) | SkillActionTable.csv |
| V21 씨 서펜트 버스트 | 5101019 | `icon` | 1 | 0 | 32×32 | 있음 | 368ada66c69c4625b527d8a765214e7a | JobSkillTable.IconRUID | JobSkillTable.csv |
| V21 씨 서펜트 버스트 | 5101019 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V21 씨 서펜트 버스트 | 5101019 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V21 씨 서펜트 버스트 | 5101019 | `effect` | 18(+빈 1) | 1380 | 996×496 | 있음 | 41922ac06497496996034331718a22c4 | A단계 업로드(최신 원본) |  |
| V21 씨 서펜트 버스트 | 5101019 | `hit/0` | 11 | 660 | 148×136 | 있음 | 8077f59e1c554eab9e5e2c3d90ad5d0a | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `icon` | 1 | 0 | 32×32 | 있음 | 23d90eb53dcc46bf9b7986ab28712d0c | JobSkillTable.IconRUID | JobSkillTable.csv |
| V22 럭키 다이스 | 5111007 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V22 럭키 다이스 | 5111007 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V22 럭키 다이스 | 5111007 | `icon1` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V22 럭키 다이스 | 5111007 | `icon2` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V22 럭키 다이스 | 5111007 | `icon3` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V22 럭키 다이스 | 5111007 | `icon4` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V22 럭키 다이스 | 5111007 | `icon5` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V22 럭키 다이스 | 5111007 | `effect` | 16 | 960 | 276×284 | 있음 | 86e71eb9167d4ffa8fcb710bbf9008cd | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected/1` | 25(+빈 1) | 1980 | 276×280 | 있음 | f9be402b688b46c2bedb6baf25838178 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected/2` | 20(+빈 1) | 1680 | 128×236 | 있음 | 7a0e4c2257774e8e8af9f8c5dd8e94c4 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected/3` | 20(+빈 1) | 1680 | 128×236 | 있음 | 693373de601544b4b5625eb745f7c8a3 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected/4` | 20(+빈 1) | 1680 | 128×236 | 있음 | bd9dffaa9c9a4563ade0b2a11597ca53 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected/5` | 20(+빈 1) | 1680 | 128×236 | 있음 | 2e391e2bda2b458585393dc49885c76b | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected/6` | 19(+빈 1) | 1620 | 128×232 | 있음 | c7879e475f5843b8abc9d8a9c3285910 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected/7` | 20(+빈 1) | 1680 | 128×236 | 있음 | 8855c5d07e624d6cac689a4a59f7fb90 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected0/2` | 17(+빈 1) | 1860 | 308×304 | 있음 | 5ef34200a32943ad98d5e0d387b05931 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected0/3` | 17(+빈 1) | 1860 | 308×304 | 있음 | 5080e03fa6854300a91ae8fe87141da4 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected0/4` | 17(+빈 1) | 1860 | 308×304 | 있음 | a6d61fd96caf4405a9db6e3c4510243a | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected0/5` | 17(+빈 1) | 1860 | 308×304 | 있음 | 3926b0c9494e45a7846180bf7b3e5245 | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected0/6` | 17(+빈 1) | 1860 | 308×304 | 있음 | 51b641129917486293d813a67c66f07a | A단계 업로드(최신 원본) |  |
| V22 럭키 다이스 | 5111007 | `affected0/7` | 17(+빈 1) | 1860 | 308×304 | 있음 | 5c4a7d1b7d0144238bab66871ac05b1c | A단계 업로드(최신 원본) |  |
| V23 터닝 킥 | 5111002 | `icon` | 1 | 0 | 32×32 | 있음 · 중복 | e22e5f4a9ac44089b63d3e1bbb170ff9 | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V23 터닝 킥 | 5111002 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) · 중복 |  |  |  |
| V23 터닝 킥 | 5111002 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) · 중복 |  |  |  |
| V23 터닝 킥 | 5111002 | `mob` | 3 | 300 | 66×18 | 있음 · 중복 | 4faa86a8987b45889f09638bd567b3ab | A단계 업로드(최신 원본) |  |
| V23 터닝 킥 | 5111002 | `effect` | 15 | 870 | 684×336 | 있음 · 중복 | 365c42a07048407bab7fd352bfb5a079 | V2 업로드(최신 원본) | SkillFxTable.csv |
| V23 터닝 킥 | 5111002 | `effect0` | 3 | 150 | 184×188 | 있음 · 중복 | 3a47c825914149b48eb4cfc3bb767f1c | A단계 업로드(최신 원본) |  |
| V23 터닝 킥 | 5111002 | `hit/0` | 6 | 360 | 296×180 | 있음 · 중복 | a6a43e982b864540a57ffa81daeaeae9 | V2 업로드(최신 원본) | SkillActionTable.csv |
| V24 피스트 인레이지 | 5121007 | `icon` | 1 | 0 | 32×32 | 있음 | 2b804fbc4bfa4f5a9b725623110503c4 | JobSkillTable.IconRUID | JobSkillTable.csv |
| V24 피스트 인레이지 | 5121007 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V24 피스트 인레이지 | 5121007 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V24 피스트 인레이지 | 5121007 | `effect` | 16(+빈 1) | 840 | 700×324 | 있음 | 073c5ebe2dce4be9b2dff7d775bc0018 | V2 업로드(최신 원본) | SkillFxTable.csv |
| V24 피스트 인레이지 | 5121007 | `hit/0` | 10 | 600 | 264×228 | 있음 | 486146a9ffff4e568800b68e8276b52c | V2 업로드(최신 원본) | SkillActionTable.csv |
| V24 피스트 인레이지 | 5121007 | `hit2` | 6 | 360 | 276×172 | 있음 | cdbd6ad507bf47c8adc72f3957b60e5c | A단계 업로드(최신 원본) |  |
| V24 피스트 인레이지 | 5121007 | `special` | 12 | 720 | 300×260 | 있음 | 0673355776b141dea443d994958e7c66 | A단계 업로드(최신 원본) |  |
| V24 피스트 인레이지 | 5121007 | `ball/0` | 12 | 390 | 548×100 | 있음 | 88e1ace8f5d34e9da7b024e739741024 | A단계 업로드(최신 원본) |  |
| V24 피스트 인레이지 | 5121007 | `ball/front` | 1 | 0 | 118×67 | 있음 | a02f3dd71e014431af1b5ee0e0c742ea | A단계 업로드(최신 원본) |  |
| V24 피스트 인레이지 | 5121007 | `ball/rear` | 1 | 0 | 118×67 | 있음 | 9a62cfe2fdb64b8a901fe5fe8e1bdb41 | A단계 업로드(최신 원본) |  |
| V25 전함 노틸러스 | 5121013 | `icon` | 1 | 0 | 32×32 | 있음 | 0effbe1915774a96a54dd538f7971bd5 | JobSkillTable.IconRUID | JobSkillTable.csv |
| V25 전함 노틸러스 | 5121013 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 0439017995b4478c84deb1e54f293e58 | MSW팩 |  |
| V25 전함 노틸러스 | 5121013 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | dcff585d47df47ceb9cf61490d8d1e87 | MSW팩 |  |
| V25 전함 노틸러스 | 5121013 | `effect` | 18 | 1620 | 292×248 | 있음 | 40f6bf32dd7c4e84824741ec8b0dff17 | SkillFxTable | SkillFxTable.csv |
| V25 전함 노틸러스 | 5121013 | `screen` | 34 | 3060 | 1500×996 | 있음 | 2fc0987181b5467fae2b026b5cbdedfb | A단계 업로드(최신 원본) |  |
| V25 전함 노틸러스 | 5121013 | `hit/0` | 9 | 540 | 252×260 | 있음 | 9a3aab71f22b4f4a91623dd998748516 | A단계 업로드(최신 원본) |  |
| V25 노틸러스 | 5221022 | `summon/stand` | 16 | 1440 | 432×367 | 있음 | 1fc7ef1d66364d778ff13a307b065203 | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |
| V25 노틸러스 | 5221022 | `summon/die` | 14 | 0 | 432×364 | 있음 | ed827039b5404f64b02164bcf2049e59 | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |
| V25 노틸러스 | 5221022 | `hit/0` | 10 | 600 | 289×344 | 있음 | ffcc594cf76543acbea5edf0c06e71d0 | 스킬 개편 업로드(2027-01-01, 최신 원본) | BreakNewLogic.mlua |
| V26 훅 봄버 | 5121016 | `icon` | 1 | 0 | 32×32 | 있음 | d8c5e12e2a6640bfa9aa6652ca79660b | JobSkillTable.IconRUID | HeroSkillTable.csv,JobSkillTable.csv |
| V26 훅 봄버 | 5121016 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 4378893821d44d09a4d83e0d4add5cfe | MSW팩 |  |
| V26 훅 봄버 | 5121016 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 0b01ac39e98548fc969c994eda274d70 | MSW팩 |  |
| V26 훅 봄버 | 5121016 | `effect` | 15 | 900 | 664×392 | 있음 | 758db56a0d13483f9a303ca96f146201 | SkillFxTable | SkillActionTable.csv,SkillFxTable.csv |
| V26 훅 봄버 | 5121016 | `hit/0` | 7 | 420 | 256×244 | 있음 | 4fb23240cd4540c58de05f02e3fe08cb | A단계 업로드(최신 원본) |  |
| V27 라이트닝 폼 | 400051002 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | 79f554354f9644ebb34afad777675da0 | MSW팩 |  |
| V27 라이트닝 폼 | 400051002 | `icon` | 1 | 0 | 32×32 | 있음 | 56d90b1440614f6384933d79bc479a2d | JobSkillTable.IconRUID | JobSkillTable.csv |
| V27 라이트닝 폼 | 400051002 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 1fe30e296adb4556ab3c17119fa20cf0 | MSW팩 |  |
| V27 라이트닝 폼 | 400051002 | `effect` | 13 | 1170 | 304×388 | 있음 | 806b9b9b11c2461b9e51017cc7225dc3 | A단계 업로드(최신 원본) |  |
| V27 라이트닝 폼 | 400051002 | `special` | 6(+빈 3) | 720 | 136×132 | 있음 | 2a1f7b65a05d4d808c6c5d2ee27fc220 | MSW팩 |  |
| V27 라이트닝 폼 | 400051002 | `special0` | 6 | 720 | 128×128 | 있음 | 86df9c91b232472593c36c62adde201b | MSW팩 |  |
| V27 라이트닝 폼 | 400051002 | `effect1` | 12 | 0 | 461×433 | 있음 | 6bcf9c5d08554ac7b414fc2c6ddfd81c | MSW팩 |  |
| V27 라이트닝 폼 | 400051002 | `effect2` | 12 | 1440 | 461×433 | 있음 | 179f97aa025c4a5f8acc4148481810d4 | MSW팩 |  |
| V27 라이트닝 폼 | 400051002 | `number*/*` | 9 | 0 | 7×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| V28 피스트 인레이지 VI | 5141000 | `icon` | 1 | 0 | 32×32 | 있음 | aa25af8fd23147f9abe6754aeba5fd44 | JobSkillTable.IconRUID | JobSkillTable.csv |
| V28 피스트 인레이지 VI | 5141000 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | de4a20aa42e24c36b569ee47e8cfe21e | MSW팩 |  |
| V28 피스트 인레이지 VI | 5141000 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | cc6da14ffe624c7ab967e465215e8ce6 | MSW팩 |  |
| V28 피스트 인레이지 VI | 5141000 | `effect` | 16(+빈 1) | 930 | 740×464 | 있음 | 382ee512700b4d92b1628dcdbce529b1 | MSW팩 |  |
| V28 피스트 인레이지 VI | 5141000 | `effect0` | 16(+빈 1) | 870 | 584×364 | 있음 | 90d4195a7c2b4b4ab3632df9c66948d0 | MSW팩 |  |
| V28 피스트 인레이지 VI | 5141000 | `hit/0` | 8 | 480 | 188×192 | 있음 | 8c8621fd03ac49f692c2082ea29fd065 | MSW팩 |  |
| V28 피스트 인레이지 VI | 5141000 | `special` | 12 | 720 | 300×260 | 있음 | 33a4d24771ea4e11af79e751840f9227 | MSW팩 |  |
| V28 피스트 인레이지 VI | 5141000 | `ball/0` | 12 | 390 | 548×100 | 있음 | d5ef7750cd8c4fd2b8175eaf376daf64 | MSW팩 |  |
| V28 피스트 인레이지 VI | 5141000 | `ball/front` | 1 | 0 | 118×67 | 있음 | 319090c06d1b4dfdaeb7c1a42d404ffa | A단계 업로드(최신 원본) |  |
| V28 피스트 인레이지 VI | 5141000 | `ball/rear` | 1 | 0 | 118×67 | 있음 | 4a615704cfa74544be27a8b42b87ff8b | A단계 업로드(최신 원본) |  |
| V29 전함 노틸러스 VI | 5141009 | `icon` | 1 | 0 | 32×32 | 있음 | 4c226878b3654b6aba9d521cfa85f3fa | JobSkillTable.IconRUID | JobSkillTable.csv |
| V29 전함 노틸러스 VI | 5141009 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | ab046ef0750045e3b5782ffda86c4fe2 | MSW팩 |  |
| V29 전함 노틸러스 VI | 5141009 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 93903827fc1d43f6b5a194a2c0e2bf24 | MSW팩 |  |
| V29 전함 노틸러스 VI | 5141009 | `effect` | 17 | 1530 | 428×384 | 있음 | d0bcabe75aad4375b5449f188e1864b9 | MSW팩 |  |
| V29 전함 노틸러스 VI | 5141009 | `effect0` | 40 | 3600 | 1568×968 | 있음 | 4000780f4d9341e191a103add97ecff5 | MSW팩 |  |
| V29 전함 노틸러스 VI | 5141009 | `hit/0` | 10 | 600 | 224×208 | 있음 | ab46cc893518434aac0b22f3c8152c6f | MSW팩 |  |
| V30 훅 봄버 VI | 5141015 | `icon` | 1 | 0 | 32×32 | 있음 | 0eb53ce513e14438b8be1e8217cda367 | JobSkillTable.IconRUID | JobSkillTable.csv |
| V30 훅 봄버 VI | 5141015 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V30 훅 봄버 VI | 5141015 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V30 훅 봄버 VI | 5141015 | `effect` | 12 | 720 | 804×700 | 있음 | c0dc0ad739ce4494b2f9daeade6d35d8 | A단계 업로드(최신 원본) |  |
| V30 훅 봄버 VI | 5141015 | `hit/0` | 7 | 420 | 148×140 | 있음 | 80685510cefe41b3b072df9e75e808cc | A단계 업로드(최신 원본) |  |
| V31 헤이메이커 | 5141507 | `icon` | 1 | 0 | 32×32 | 있음 | 8d06f7c8173e424d8a395de616b8eeb0 | JobSkillTable.IconRUID | JobSkillTable.csv |
| V31 헤이메이커 | 5141507 | `iconMouseOver` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V31 헤이메이커 | 5141507 | `iconDisabled` | 1 | 0 | 32×32 | 보류(아이콘 변형: 마우스오버·비활성·단계별 버프 아이콘, 지금 게임에서 안 씀) |  |  |  |
| V31 헤이메이커 | 5141507 | `special` | 16 | 960 | 516×392 | 있음 | 1d9e9e32b0524accb1ce65d1d3c614c5 | A단계 업로드(최신 원본) |  |
| V31 헤이메이커 | 5141507 | `hit/0` | 9 | 540 | 176×172 | 있음 | 74f657f26c2449b5a114aa2aca7a0414 | A단계 업로드(최신 원본) |  |
| V31 헤이메이커 | 5141507 | `number*/*` | 10 | 0 | 11×11 | 보류(버프 아이콘 위 중첩 숫자 UI, 전투 연출 아님) |  |  |  |
| V32 인듀어런스 | 5100013 | `icon` | 1 | 0 | 32×32 | 있음 | 0fb5ede0a8974438ac8962814ee4443a | JobSkillTable.IconRUID | JobSkillTable.csv |
| V32 인듀어런스 | 5100013 | `iconMouseOver` | 1 | 0 | 32×32 | 있음 | cbb5b46523624f98983a2f8c021caaaf | MSW팩 |  |
| V32 인듀어런스 | 5100013 | `iconDisabled` | 1 | 0 | 32×32 | 있음 | 958445e2059f42008bd6543b438ef2a3 | MSW팩 |  |

## 영상(video) 노드 — 업로드 불가

원본 XML 에 `screen/video`(길이만)로 들어 있고 추출 데이터에 영상 파일이 없다. 그림 클립으로 대신해야 한다.

- V15 리버레이트 넵투누스 (5141500): screen/video
- H27 스피릿 칼리버 (1141500): screen/video
- B26 홀리 어드밴트 (2341500): screen/video
- N29 생사여탈 (4141500): screen/video
- A29 어센던트 셰이드 (3141500): screen/video
- V31 헤이메이커 (5141507): screen/video

## 원본 데이터가 없어 그림도 없는 스킬

- A03 인플레임 — 인플레임: _Strings·XML 모두 없음(삭제 스킬). 대체할 보우마스터 화염 스킬이 지금 데이터에 없음
- V05 트랜스폼 — 트랜스폼(5111005)·스트라이커 트랜스폼(15111002) 모두 _Strings 에만 있고 스킬 XML 데이터 없음
- V06 드래곤 스트라이크 — 드래곤 스트라이크(5121001/5121019)는 _Strings 에만 있고 XML 데이터 없음
