package com.scriptura.app;

import org.junit.Test;
import static org.junit.Assert.*;

public class ReaderTapGestureTest {
    @Test public void shortStationaryTapIsEligible(){
        ReaderTapGesture g=new ReaderTapGesture(12,250);
        g.begin(50,60,1000,false);
        assertTrue(g.finish(52,63,1100,false));
        assertFalse(g.finish(52,63,1101,false));
    }
    @Test public void scrollAndReturnToStartIsNotATap(){
        ReaderTapGesture g=new ReaderTapGesture(12,250);
        g.begin(0,0,1000,false);g.move(0,25);g.move(0,0);
        assertFalse(g.finish(0,0,1100,false));
    }
    @Test public void diagonalMotionBeyondSlopIsNotATap(){
        ReaderTapGesture g=new ReaderTapGesture(12,250);
        g.begin(0,0,0,false);
        assertFalse(g.finish(9,9,100,false));
    }
    @Test public void longPressIsNotATap(){
        ReaderTapGesture g=new ReaderTapGesture(12,250);
        g.begin(0,0,0,false);
        assertFalse(g.finish(0,0,500,false));
    }
    @Test public void cancelAndMultitouchDoNotToggle(){
        ReaderTapGesture g=new ReaderTapGesture(12,250);
        g.begin(0,0,0,false);g.cancel();
        assertFalse(g.finish(0,0,100,false));
        g.begin(0,0,200,false);
        assertTrue(g.finish(0,0,250,false));
    }
    @Test public void selectionAtEitherEndTakesPriority(){
        ReaderTapGesture g=new ReaderTapGesture(12,250);
        g.begin(0,0,0,true);
        assertFalse(g.finish(0,0,100,false));
        g.begin(0,0,200,false);
        assertFalse(g.finish(0,0,250,true));
    }
}
