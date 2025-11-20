import {
    useVoiceAssistant,
    BarVisualizer,
    VoiceAssistantControlBar,
    useTranscriptions,
    useLocalParticipant,
  } from "@livekit/components-react";
  import { Track } from "livekit-client";
  import { useMemo } from "react";
  import "./SimpleVoiceAssistant.css";
  
  const Message = ({ type, text }) => {
    return (
      <div className="message">
        <strong className={`message-${type}`}>
          {type === "agent" ? "Agent: " : "You: "}
        </strong>
        <span className="message-text">{text}</span>
      </div>
    );
  };
  
  const SimpleVoiceAssistant = () => {
    // Agent-side (LLM) transcription + audio
    const { state, audioTrack, agentTranscriptions = [] } = useVoiceAssistant();
  
    // Local user (mic) info
    const { localParticipant, microphoneTrack } = useLocalParticipant();
  
    // New API: all transcriptions for this user (by identity)
    const userTranscriptions = useTranscriptions({
      participantIdentities: localParticipant
        ? [localParticipant.identity]
        : undefined,
    });
  
    // Build a trackRef for the visualizer (optional but nice)
    const micTrackRef = useMemo(() => {
      if (!localParticipant || !microphoneTrack) return undefined;
  
      return {
        participant: localParticipant,
        source: Track.Source.Microphone,
        publication: microphoneTrack,
      };
    }, [localParticipant, microphoneTrack]);
  
    // Combine agent + user messages into a single sorted list
    const messages = useMemo(() => {
      const agentMsgs = agentTranscriptions.map((t,index) => ({
        id: t.id,
        text: t.text,
        type: "agent",
        time: t.firstReceivedTime ?? t.timestamp ?? 0,
        seq: index,
      }));
  
      const userMsgs = userTranscriptions.map((t,index) => ({
        id:
          t.streamInfo?.id ??
          `${t.participantInfo?.identity}-${t.streamInfo?.timestampMs}`,
        text: t.text,
        type: "user",
        time: t.streamInfo?.timestampMs ?? 0,
        seq: index,
      }));
  
      return [...agentMsgs, ...userMsgs].sort((a, b) => {
        // 1️⃣ sort by time first
        if (a.time !== b.time) return a.time - b.time;
    
        // 2️⃣ if same time, always show user before agent
        if (a.type !== b.type) {
          return a.type === "user" ? -1 : 1; // user first
        }
    
        // 3️⃣ same type & same time → keep their original order
        return a.seq - b.seq;
      });
    }, [agentTranscriptions, userTranscriptions]);
  
    return (
      <div className="voice-assistant-container">
        <div className="visualizer-container">
          {micTrackRef && (
            <BarVisualizer state={state} barCount={7} trackRef={micTrackRef} />
          )}
        </div>
  
        <div className="control-section">
          <VoiceAssistantControlBar />
          <div className="conversation">
            {messages.map((msg) => (
              <Message key={msg.id} type={msg.type} text={msg.text} />
            ))}
          </div>
        </div>
      </div>
    );
  };
  
  export default SimpleVoiceAssistant;
  