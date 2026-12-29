import React from "react";
import { Composition } from "remotion";
import { DemoVo, FPS, TOTAL } from "./DemoVo";
import { Demo3D } from "./Demo3D";
import { Mau } from "./Mau";
export const Root: React.FC = () => (<>
  <Composition id="BaNhung-Vo-Demo" component={DemoVo} durationInFrames={TOTAL} fps={FPS} width={1920} height={1080} />
  <Composition id="BaNhung-Vo-3D" component={Demo3D} durationInFrames={TOTAL} fps={FPS} width={1920} height={1080} />
  <Composition id="BaNhung-Mau" component={Mau} durationInFrames={1} fps={FPS} width={1920} height={1080} />
</>);
