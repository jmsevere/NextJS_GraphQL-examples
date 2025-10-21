import { gql } from '@apollo/client';

export const GET_LAST_PING = gql`
  query LastPing {
    lastPing
  }
`;

export const SEND_PING = gql`
  mutation Ping {
    ping
  }
`;

export const PING_UPDATED_SUBSCRIPTION = gql`
  subscription PingUpdated {
    pingUpdated
  }
`;
