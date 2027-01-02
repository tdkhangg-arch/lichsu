import { ChloeF, DCF } from "./ChloeF"; import { ChloeKH } from "./ChloeKH"; import { BrockF, DBF } from "./BrockF"; import { BrockB, DBB } from "./BrockB"; import { BrockA, DBA } from "./BrockA"; import { BrockKH } from "./BrockKH"; import { BangQC } from "./BangQC"; import { BangBL } from "./BangBL"; import { DTR, Truong } from "./Truong"; import { DTL, TruongLon } from "./TruongLon"; import { Chuong1, DC1 } from "./Chuong1"; import { Chuong2, DC2 } from "./Chuong2"; import { Chuong3, DC3 } from "./Chuong3"; import { Chuong4, DC4 } from "./Chuong4"; import { Chuong5, DC5 } from "./Chuong5"; import { Chuong6, DC6 } from "./Chuong6"; import { DauBong, DCD } from "./DauBong"; import { Chuong7, DC7 } from "./Chuong7"; import { Chuong8, DC8 } from "./Chuong8"; import { Chuong15, DC15 } from "./Chuong15"; import { Chuong16, DC16 } from "./Chuong16"; import { DauNui, DCN } from "./DauNui"; import { TiaChop, DCL } from "./TiaChop"; import { KhoLuyen, DCT } from "./KhoLuyen"; import { BangMat } from "./BangMat"; import { BangTuoi } from "./BangTuoi"; import { Noi } from "./Noi"; import { BangDan } from "./BangDan"; import React from "react";
import { BangCho } from "./BangCho";
import { DAIN, NoiDong } from "./NoiDong";
import { DAIBR, TranBram } from "./TranBram";
import { DAIC1, TranCas1 } from "./TranCas1";
import { MoDau, DAIMD } from "./MoDau";
import { TranIsoMo, DAIMO, TranIsolde3, DAII3 } from "./TranIsoMo";
import { TranCas2, DAIC2 } from "./TranCas2"; import { TranCas3, DAIC3 } from "./TranCas3"; import { TranTat, DAITT } from "./TranTat"; import { BangCang, DAICG } from "./BangCang";
import { DAIB2, TranBram2 } from "./TranBram2";
import { DAIIS, TranIsolde } from "./TranIsolde";
import { DAII2, TranIsolde2 } from "./TranIsolde2";
import { DAIWR, TranWren } from "./TranWren";
import { DAIW2, TranWren2 } from "./TranWren2";
import { Composition } from "remotion";
import { THU, Thu } from "./Thu";
import { TR, Tran } from "./Tran"; import { Tran3 } from "./Tran3"; import { DAI4, Tran4 } from "./Tran4"; import { DN2, Dien2 } from "./Dien2"; import { DN, Dien } from "./Dien"; import { BangDong, DG } from "./BangDong"; import { BangThu } from "./BangThu"; import { BangCanh } from "./BangCanh";
import { BangNguoi } from "./BangNguoi";
import { LEN_LUA, Lua } from "./Lua";
import { DemoVo, FPS, HI, TOTAL } from "./DemoVo";
import { Demo3D } from "./Demo3D";
import { Bay, BAY } from "./Bay";
import { CastSheet, SchoolSheet, ZeroSheet, MoodSheet, GaugeScene, BodySheet } from "./Cast";
import { HopDemo, LEN } from "./Hop";
import { HeroSheet } from "./Hero";
import { Chinh } from "./Chinh";
import { Mau } from "./Mau";
import { Chuyen } from "./Chuyen";
export const Root: React.FC = () => (<>
  <Composition id="BaNhung-Vo-Demo" component={DemoVo} durationInFrames={TOTAL} fps={FPS} width={1920} height={1080} />
  <Composition id="BaNhung-Vo-3D" component={Demo3D} durationInFrames={TOTAL * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="BaNhung-Mau" component={Mau} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="BaNhung-Chuyen" component={Chuyen} durationInFrames={TOTAL * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="BaNhung-Bay" component={Bay} durationInFrames={BAY * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="WhatIf-NhanVat" component={Chinh} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="WhatIf-Hero" component={HeroSheet} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Cast" component={CastSheet} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-School" component={SchoolSheet} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Zero" component={ZeroSheet} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Body" component={BodySheet} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Mood" component={MoodSheet} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Gauge" component={GaugeScene} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Nguoi" component={BangNguoi} durationInFrames={1} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Thu" component={Thu} durationInFrames={THU * 30 * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="Shadow-BangThu" component={BangThu} durationInFrames={4} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Tran" component={Tran} durationInFrames={TR * 30 * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="Shadow-Dong" component={BangDong} durationInFrames={DG * 60 + 5} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Dien" component={Dien} durationInFrames={DN * 30 * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="Shadow-Tran3" component={Tran3} durationInFrames={TR * 30 * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="Shadow-Tran4" component={Tran4} durationInFrames={Math.round(DAI4 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Dien2" component={Dien2} durationInFrames={DN2 * 30 * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="Shadow-C5" component={Chuong5} durationInFrames={Math.round(DC5 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C6" component={Chuong6} durationInFrames={Math.round(DC6 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C7" component={Chuong7} durationInFrames={Math.round(DC7 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C8" component={Chuong8} durationInFrames={Math.round(DC8 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C15" component={Chuong15} durationInFrames={Math.round(DC15 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C16" component={Chuong16} durationInFrames={Math.round(DC16 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C6D" component={DauBong} durationInFrames={Math.round(DCD * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C6N" component={DauNui} durationInFrames={Math.round(DCN * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C6L" component={TiaChop} durationInFrames={Math.round(DCL * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C6T" component={KhoLuyen} durationInFrames={Math.round(DCT * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C4" component={Chuong4} durationInFrames={Math.round(DC4 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C3" component={Chuong3} durationInFrames={DC3 * 60} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C2" component={Chuong2} durationInFrames={DC2 * 60} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-C1" component={Chuong1} durationInFrames={Math.round(DC1 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-TruongLon" component={TruongLon} durationInFrames={DTL * 60} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Truong" component={Truong} durationInFrames={DTR * 60} fps={60} width={1920} height={1080} />
  <Composition id="BL-BrockKH" component={BrockKH} durationInFrames={960} fps={60} width={1920} height={1080} />
  <Composition id="BL-ChloeKH" component={ChloeKH} durationInFrames={720} fps={60} width={1920} height={1080} />
  <Composition id="BL-ChloeF" component={ChloeF} durationInFrames={Math.round(DCF * 60)} fps={60} width={1920} height={1080} />
  <Composition id="BL-BrockF" component={BrockF} durationInFrames={Math.round(DBF * 60)} fps={60} width={1920} height={1080} />
  <Composition id="BL-BrockB" component={BrockB} durationInFrames={DBB * 60} fps={60} width={1920} height={1080} />
  <Composition id="BL-BrockA" component={BrockA} durationInFrames={DBA * 60} fps={60} width={1920} height={1080} />
  <Composition id="BL-QC" component={BangQC} durationInFrames={600} fps={60} width={1920} height={1080} />
  <Composition id="BL-Bang" component={BangBL} durationInFrames={720} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Tuoi" component={BangTuoi} durationInFrames={3} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Mat" component={BangMat} durationInFrames={8} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Dan" component={BangDan} durationInFrames={3} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Cho" component={BangCho} durationInFrames={5} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Noi" component={Noi} durationInFrames={8} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-NoiDong" component={NoiDong} durationInFrames={Math.round(DAIN * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Bram" component={TranBram} durationInFrames={Math.round(DAIBR * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Bram2" component={TranBram2} durationInFrames={Math.round(DAIB2 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Cang" component={BangCang} durationInFrames={DAICG * 60} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Cas1" component={TranCas1} durationInFrames={Math.round(DAIC1 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Cas2" component={TranCas2} durationInFrames={Math.round(DAIC2 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Cas3" component={TranCas3} durationInFrames={Math.round(DAIC3 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-TatCa" component={TranTat} durationInFrames={Math.round(DAITT * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Isolde3" component={TranIsolde3} durationInFrames={Math.round(DAII3 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-IsoMo" component={TranIsoMo} durationInFrames={Math.round(DAIMO * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Isolde" component={TranIsolde} durationInFrames={Math.round(DAIIS * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Isolde2" component={TranIsolde2} durationInFrames={Math.round(DAII2 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Wren2" component={TranWren2} durationInFrames={Math.round(DAIW2 * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Wren" component={TranWren} durationInFrames={Math.round(DAIWR * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-MoDau" component={MoDau} durationInFrames={Math.round(DAIMD * 60)} fps={60} width={1920} height={1080} />
  <Composition id="Shadow-Canh" component={BangCanh} durationInFrames={3} fps={FPS} width={1920} height={1080} />
  <Composition id="Shadow-Lua" component={Lua} durationInFrames={LEN_LUA * HI} fps={FPS * HI} width={1920} height={1080} />
  <Composition id="Shadow-Hop" component={HopDemo} durationInFrames={LEN * HI} fps={FPS * HI} width={1920} height={1080} />
</>);
