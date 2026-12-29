import java.io.*; import java.util.*; import java.time.*;
import mekhq.*; import mekhq.campaign.*; import mekhq.campaign.force.*; import mekhq.campaign.unit.*; import mekhq.campaign.personnel.*; import mekhq.campaign.personnel.enums.*; import mekhq.campaign.personnel.skills.*; import mekhq.campaign.campaignOptions.*; import mekhq.campaign.universe.*; import mekhq.campaign.finances.*; import mekhq.campaign.finances.enums.*;
import megamek.common.loaders.*; import megamek.common.units.*; import megamek.common.battleArmor.BattleArmor; import megamek.common.enums.*; import megamek.common.icons.*; import megamek.common.enums.SkillLevel;
import mekhq.campaign.personnel.enums.Phenotype;
public class Builder {
  static final LocalDate D=LocalDate.of(3133,5,10); static Campaign c; static ForceHumanResources hr; static final Random R=new Random(3133);
  static void o(String s){Harness.out(s);}
  static UUID id(String s){return UUID.nameUUIDFromBytes(("steelwolves:"+s).getBytes());}
  static Formation form(String n, Formation p){Formation f=new Formation(n); c.getPlayerForce().addFormation(f,p,c); return f;}
  // unit, gunnery, piloting, rank, name (commander)
  static mekhq.campaign.unit.Unit unit(Formation f,String key,int g,int p,int rank,String name,Gender gen) throws Exception {
    MekSummary ms=MekSummaryCache.getInstance().getMek(key); if(ms==null){o("NO UNIT "+key); return null;}
    Entity e=new MekFileParser(ms.getSourceFile(),ms.getEntryName()).getEntity();
    e.getCrew().setGunnery(g,0); e.getCrew().setPiloting(p,0); e.getCrew().setGender(gen,0);
    mekhq.campaign.unit.Unit u=c.addNewUnit(e,true,0);
    c.getPlayerForce().addUnitToFormation(u,f.getId(),c);
    List<Person> crew=u.getCrew(); int i=0;
    for(Person q:crew){ clan(q,e instanceof BattleArmor?Phenotype.ELEMENTAL:e instanceof Mek?Phenotype.MEKWARRIOR:Phenotype.VEHICLE); q.setRank(4); q.setRankLevel(0); c.getPlayerForce(); if(i++==0){q.setRank(rank); if(name!=null) name(q,name);} }
    if(crew.isEmpty()) o("NO CREW "+key);
    o("UNIT "+f.getName()+" | "+u.getName()+" | BV "+e.calculateBattleValue(true,true)+" | crew "+crew.size()+" full="+u.isFullyCrewed()+" | "+(crew.isEmpty()?"":u.getCommander().getFullTitle()));
    return u; }
  static void clan(Person q,Phenotype ph){ q.setClanPersonnel(true); q.setPhenotype(ph); q.setSurname(""); q.setBloodname(""); q.setOriginFaction(Factions.getInstance().getFaction("CW")); }
  static final Set<String> used=new HashSet<>();
  static void name(Person q,String n){ q.setGivenName(n); q.setSurname(""); used.add(n); }
  static Person hire(PersonnelRole r,SkillLevel l,int rank,String name){ Person q=hr.newPerson(c,r); clan(q,Phenotype.NONE); PersonUtility.overrideSkills(c,q,r,l,true); if(name!=null)name(q,name); if(!hr.recruitPerson(c,q,true,true)) o("NOT HIRED "+r); q.setRank(rank); return q; }
  static <T> void opt(CampaignOption<T> k,T v){c.getCampaignOptions().set(k,v);}
  static void run(String out) throws Exception {
    c=CampaignFactory.createCampaign();
    CampaignPreset ps=CampaignPreset.parseFromFile(new File("data/campaignPresets/1 - New Players Start Here.xml")); ps.applyContinuousOptions(c);
    c.setLocalDate(D); c.setCampaignStartDate(D); c.getGameOptions().getOption(megamek.common.options.OptionsConstants.ALLOWED_YEAR).setValue(c.getGameYear()); c.setGMMode(false);
    opt(CampaignOption.REQUIRE_SUPPORT_FORCE_TRANSPORTATION,false); opt(CampaignOption.USE_RANDOM_RETIREMENT,false); opt(CampaignOption.USE_CONTRACT_COMPLETION_RANDOM_RETIREMENT,false);
    opt(CampaignOption.USE_RANDOM_DEPENDENT_ADDITION,false); opt(CampaignOption.USE_RANDOM_DEPENDENT_REMOVAL,false); opt(CampaignOption.ANNOUNCE_BIRTHDAYS,false); opt(CampaignOption.ANNOUNCE_RECRUITMENT_ANNIVERSARIES,false); opt(CampaignOption.SHOW_LIFE_EVENT_DIALOG_CELEBRATIONS,false);
    opt(CampaignOption.RANDOM_PROCREATION_METHOD,RandomProcreationMethod.NONE); opt(CampaignOption.RANDOM_MARRIAGE_METHOD,RandomMarriageMethod.NONE); opt(CampaignOption.RANDOM_DIVORCE_METHOD,RandomDivorceMethod.NONE);
    opt(CampaignOption.CLAN_TECH_POST_INVASION_PRICE_MULTIPLIER,1.0); opt(CampaignOption.CONTRACT_MARKET_METHOD,mekhq.campaign.market.enums.ContractMarketMethod.NONE); opt(CampaignOption.STRAT_CON_PLAY_TYPE,mekhq.campaign.digitalGM.stratCon.gm.StratConPlayType.DISABLED);
    opt(CampaignOption.TRACK_FACTION_STANDING,false); opt(CampaignOption.SIMULATE_GRAY_MONDAY,false);
    PlayerForce f=c.getPlayerForce(); f.setFaction(Factions.getInstance().getFaction("CW")); f.setRankSystem(mekhq.campaign.personnel.ranks.Ranks.getRankSystemFromCode("CLAN")); f.setName("Steel Wolves"); f.getFormations().setName("Steel Wolves"); f.setCamouflage(new Camouflage("Dark Age Splinter Groups/","Steel Wolves.jpg"));
    c.setStartingSystem(c.getSystemById("Tigress").getPrimaryPlanet()); hr=f.getHumanResources();
    c.setBulkGenerationInProgress(true);
    Formation top=f.getFormations(), tri=form("Crusaders Cluster",top), al=form("Command Star",tri), be=form("Converted Star",tri), ga=form("Elemental Star",tri), de=form("Armoured Star",tri);
    var a=unit(al,"Ryoken II (Tassa)",2,2,39,"Anastasia",Gender.FEMALE); Person an=a.getCommander();
    an.setBloodname("Kerensky"); an.setBloodhouse("Kerensky"); an.setOriginFaction(Factions.getInstance().getFaction("CWIE")); an.setOriginPlanet(c.getSystemById("Arc-Royal").getPrimaryPlanet()); an.setDateOfBirth(LocalDate.of(3105,1,1)); an.setFounder(true); an.setImmortal(true); an.setCommander(true);
    an.setBiography("Trueborn warrior of the Exiled Wolves of Arc-Royal. She won the Bloodname Kerensky in 3129 and left her Clan in August 3132. She fought on Achernar under the name Tassa Kay. On 10 May 3133 she killed Galaxy Commander Kal Radick in the circle on Tigress and took the Steel Wolves.");
    an.addSkill(SkillType.S_LEADER,6,0); an.addSkill(SkillType.S_TACTICS,5,0); an.addSkill(SkillType.S_STRATEGY,4,0); an.setEdge(3); an.resetCurrentEdge();
    var k=unit(al,"Tundra Wolf",3,4,34,"Kriya",Gender.FEMALE); 
    unit(al,"Mad Cat (Timber Wolf) Prime",3,4,4,"Aldric",Gender.MALE); unit(al,"Catapult CPLT-C5A",4,4,4,"Sevrin",Gender.MALE); unit(al,"Koshi (Standard)",3,4,4,"Tamsin",Gender.FEMALE);
    unit(be,"Crosscut ED-X4M LoggerMech MOD",4,5,32,"Hollis",Gender.MALE); unit(be,"Crosscut ED-X4M LoggerMech MOD",4,5,4,"Irena",Gender.FEMALE); unit(be,"Dig Lord RCL-4M MiningMech MOD",4,5,4,"Brandt",Gender.MALE); unit(be,"Burrower DTM-1M MiningMech MOD",4,5,4,"Maren",Gender.FEMALE); unit(be,"Heavy Forester HFL-1M LoggerMech MOD",4,5,4,"Corvin",Gender.MALE);
    int[] rk={32,16,16,16,16}; String[] el={"Torvald","Signe","Rurik","Yelena","Osric"}; for(int i=0;i<5;i++) unit(ga,i<3?"Elemental Battle Armor [Laser](Sqd5)":i==3?"Elemental Battle Armor [MG](Sqd5)":"Elemental Battle Armor [Flamer](Sqd5)",i==0?3:4,5,rk[i],el[i],i%2==1?Gender.FEMALE:Gender.MALE);
    unit(de,"Condor Heavy Hover Tank (Upgrade)",3,4,32,"Dorota",Gender.FEMALE); unit(de,"Condor Heavy Hover Tank (Upgrade)",4,4,4,"Leif",Gender.MALE); unit(de,"Joust Medium Tank BE700",4,4,4,"Ansel",Gender.MALE); unit(de,"Joust Medium Tank BE700",4,5,4,"Katya",Gender.FEMALE); unit(de,"JES I Tactical Missile Carrier",4,5,4,"Piers",Gender.MALE);
    List<Person> mt=new ArrayList<>(),me=new ArrayList<>(),bt=new ArrayList<>();
    mt.add(hire(PersonnelRole.MEK_TECH,SkillLevel.ELITE,5,"Oda")); for(int i=0;i<5;i++) mt.add(hire(PersonnelRole.MEK_TECH,i<2?SkillLevel.VETERAN:SkillLevel.REGULAR,4,null)); for(int i=0;i<3;i++) me.add(hire(PersonnelRole.MECHANIC,i==0?SkillLevel.VETERAN:SkillLevel.REGULAR,4,null)); for(int i=0;i<2;i++) bt.add(hire(PersonnelRole.BA_TECH,i==0?SkillLevel.VETERAN:SkillLevel.REGULAR,4,null));
    hire(PersonnelRole.DOCTOR,SkillLevel.VETERAN,4,null); hire(PersonnelRole.DOCTOR,SkillLevel.REGULAR,4,null); 
    hire(PersonnelRole.ADMINISTRATOR_COMMAND,SkillLevel.VETERAN,5,null); hire(PersonnelRole.ADMINISTRATOR_LOGISTICS,SkillLevel.VETERAN,4,null); hire(PersonnelRole.ADMINISTRATOR_LOGISTICS,SkillLevel.REGULAR,4,null); hire(PersonnelRole.ADMINISTRATOR_TRANSPORT,SkillLevel.REGULAR,4,null); hire(PersonnelRole.ADMINISTRATOR_HR,SkillLevel.REGULAR,4,null);
    int x=0,y=0,z=0; for(var u:new ArrayList<>(c.getUnits())){ Entity e=u.getEntity(); Person t=e instanceof Mek?mt.get(x++%mt.size()):e instanceof BattleArmor?bt.get(z++%bt.size()):me.get(y++%me.size()); u.setTech(t); }
    hr.fillAsTechPool(c); hr.fillMedicPool(c);
    // given names must be unique within the force
    for(Person q:hr.getPersonnel()) if(q!=an){ if(used.contains(q.getGivenName())&&count(q.getGivenName())>1&&!isCmd(q)) { String n; do{ n=megamek.client.generator.RandomNameGenerator.getInstance().generateGivenNameSurnameSplit(q.getGender(),true,"CW")[0]; }while(used.contains(n)); q.setGivenName(n);} used.add(q.getGivenName()); }
    for(Person q:hr.getPersonnel()){ if(q.getAge(D)<21) q.setDateOfBirth(LocalDate.of(3133-22-R.nextInt(6),1+R.nextInt(12),1+R.nextInt(28))); if(q.getGivenName().equals("Kriya")) q.setDateOfBirth(LocalDate.of(3107,9,14)); q.setJoinedCampaign(D); q.setRecruitment(D); q.setLastRankChangeDate(D); }
    f.getFinances().credit(TransactionType.STARTING_CAPITAL,D,Money.of(30000000),"The war chest of the Steel Wolves");
    c.setBulkGenerationInProgress(false);
    var rep=new mekhq.campaign.reputation.camOpsReputation.ForceReputationController(); rep.initializeReputation(c); f.setCamOpsReputation(rep);
    
    try(PrintWriter pw=new PrintWriter(new OutputStreamWriter(new java.util.zip.GZIPOutputStream(new FileOutputStream(out)),"UTF-8"))){ c.writeToXML(pw,false); }
    o("personnel "+hr.getPersonnel().size()+" units "+c.getUnits().size()+" BV "+c.getUnits().stream().mapToInt(u->u.getEntity().calculateBattleValue(true,true)).sum()+" payroll "+c.getAccountant().getPayRoll());
    for(Person q:hr.getPersonnel()) o("P "+q.getFullTitle()+" | "+q.getPrimaryRole()+" | "+q.getSkillLevel(c,false)+" | age "+q.getAge(D)+" | "+(q.getUnit()==null?"":q.getUnit().getName()));
  }
  static long count(String n){return hr.getPersonnel().stream().filter(p->p.getGivenName().equals(n)).count();}
  static boolean isCmd(Person q){return q.getUnit()!=null&&q.getUnit().getCommander()==q;}
}
