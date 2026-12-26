// Wie ein Molekül aussieht. Eine neue Darstellungsart ist ein Eintrag mehr, sonst ändert sich nichts.
// kugel(element): Radius des Atoms in Å · stab: Radius der Bindung oder null (keine Stäbe) · mehrfach: Doppelbindungen als zwei Stäbe
export const DARSTELLUNGEN = [
  { id:'kugelstab', name:'Kugel und Stab', kugel:e => e.r, stab:.1, mehrfach:true },
  { id:'kalotte', name:'Ausgefüllt', kugel:e => e.voll, stab:null },
  { id:'staebe', name:'Nur Stäbe', kugel:() => .13, stab:.13, mehrfach:true },
];
